"""Garde-fous appliqués après génération : mots interdits, longueurs, format."""
import re
from pathlib import Path

KB = Path(__file__).parent / "knowledge_base"


def load_forbidden() -> list[str]:
    lines = (KB / "mots_interdits.txt").read_text(encoding="utf-8").splitlines()
    return [l.strip() for l in lines if l.strip() and not l.startswith("#")]


def all_text(network: str, draft: dict) -> str:
    if network == "linkedin":
        return "\n".join([draft["hook"], draft["corps"], draft["cta"], " ".join(draft["hashtags"])])
    if network == "x":
        return "\n".join(draft["tweets"])
    return "\n".join([draft["legende"], " ".join(draft["hashtags"])])


MOIS = "janvier|février|fevrier|mars|avril|mai|juin|juillet|août|aout|septembre|octobre|novembre|décembre|decembre"
FAITS = [
    (re.compile(rf"\b\d{{1,2}}(?:er)?\s+(?:{MOIS})\b", re.I), "date"),
    (re.compile(r"\b\d+(?:[.,]\d+)?\s?(?:€|euros?)", re.I), "prix"),
    (re.compile(r"\b20\d\d\b"), "année"),
]


def normalize(network: str, draft: dict) -> dict:
    """Corrige le format des hashtags (#mot, sans espace) que les petits modèles écrivent parfois mal."""
    def tag(h: str) -> str:
        h = re.sub(r"[\s#_]+", "", h.strip().lstrip("#_"))
        return "#" + (h.lower() if network == "instagram" else h)
    if "hashtags" in draft:
        seen, tags = set(), []
        for h in draft["hashtags"]:
            h = tag(h)
            if len(h) > 1 and h.lower() not in seen:
                seen.add(h.lower())
                tags.append(h)
        draft["hashtags"] = tags
    return draft


def invented_facts(network: str, draft: dict, source: str) -> list[str]:
    """Dates, prix ou années présents dans le brouillon mais absents du contenu source."""
    text, src = all_text(network, draft), source.lower()
    out = []
    for rx, kind in FAITS:
        for m in rx.findall(text):
            if m.lower() not in src and m not in out:
                out.append(f"{kind} « {m} »")
    return out


def check(network: str, draft: dict, forbidden: list[str], source: str | None = None) -> list[str]:
    """Retourne la liste des problèmes détectés (vide si le brouillon est conforme)."""
    issues = []
    low = all_text(network, draft).lower()
    found = [m for m in forbidden if m.lower() in low]
    if found:
        issues.append("Expressions interdites utilisées : " + ", ".join(found))
    if source is not None:
        inv = invented_facts(network, draft, source)
        if inv:
            issues.append("Informations absentes de la source (à supprimer) : " + ", ".join(inv))

    if network == "linkedin":
        n = len(draft["hashtags"])
        if not 3 <= n <= 5:
            issues.append(f"{n} hashtags au lieu de 3 à 5.")
    elif network == "x":
        for i, t in enumerate(draft["tweets"], 1):
            if len(t) > 280:
                issues.append(f"Le tweet {i} fait {len(t)} caractères (maximum 280).")
        if draft["type"] == "post" and len(draft["tweets"]) != 1:
            issues.append("Un post doit contenir exactement 1 tweet.")
        if draft["type"] == "thread" and not 3 <= len(draft["tweets"]) <= 5:
            issues.append("Un thread doit contenir 3 à 5 tweets.")
    elif network == "instagram":
        n = len(draft["hashtags"])
        if not 10 <= n <= 15:
            issues.append(f"{n} hashtags au lieu de 10 à 15.")
    return issues
