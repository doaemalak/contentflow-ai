"""Orchestration ContentFlow AI : source → RAG brand voice → 3 agents en parallèle → garde-fous."""
import html
import json
import os
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import guardrails
import mock_data
import prompts

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
MODEL = os.getenv("CONTENTFLOW_MODEL", "qwen2.5:7b")
NETWORKS = ["linkedin", "x", "instagram"]


def _ollama(path: str, payload: dict | None = None, timeout: float = 300):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(OLLAMA_HOST + path, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def ollama_ready() -> bool:
    """Vrai si le serveur Ollama répond et que le modèle est installé."""
    try:
        names = {m["name"] for m in _ollama("/api/tags", timeout=3)["models"]}
    except Exception:
        return False
    return MODEL in names or MODEL + ":latest" in names


MOCK = os.getenv("CONTENTFLOW_MOCK") == "1" or not ollama_ready()


def fetch_source(text_or_url: str) -> str:
    """Si l'entrée est une URL, récupère le texte principal de la page ; sinon renvoie l'idée brute."""
    s = text_or_url.strip()
    if not re.match(r"^https?://", s):
        return s
    req = urllib.request.Request(s, headers={"User-Agent": "Mozilla/5.0 ContentFlow-demo"})
    raw = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
    raw = re.sub(r"(?is)<(script|style|nav|header|footer|aside).*?</\1>", " ", raw)
    paras = re.findall(r"(?is)<(?:p|h1|h2|li)[^>]*>(.*?)</(?:p|h1|h2|li)>", raw)
    text = "\n".join(html.unescape(re.sub(r"<[^>]+>", "", p)).strip() for p in paras)
    text = "\n".join(l for l in text.splitlines() if len(l) > 30)
    return text[:8000] or s


class Generator:
    def __init__(self, rag):
        self.rag = rag
        self.forbidden = guardrails.load_forbidden()

    def _call_llm(self, network, messages):
        """Appel local à Ollama ; le schéma JSON est imposé via le paramètre format."""
        resp = _ollama("/api/chat", {
            "model": MODEL,
            "messages": [{"role": "system", "content": prompts.build_system(network, self.forbidden)}] + messages,
            "format": prompts.SCHEMAS[network],
            "stream": False,
            "options": {"temperature": 0.6, "num_ctx": 4096},
        })
        text = resp["message"]["content"]
        usage = {"input_tokens": resp.get("prompt_eval_count", 0), "output_tokens": resp.get("eval_count", 0)}
        return guardrails.normalize(network, json.loads(text)), text, usage

    def generate_one(self, network: str, source: str, topic: str) -> dict:
        t0 = time.time()
        shots = self.rag.few_shots(topic, network)
        context = self.rag.brand_context(topic)
        usage = {"input_tokens": 0, "output_tokens": 0}
        attempts = 1

        if MOCK:
            time.sleep(1.6)
            draft = mock_data.draft(network, topic)
            issues = guardrails.check(network, draft, self.forbidden)
        else:
            messages = [{"role": "user", "content": prompts.build_user_message(source, context, shots)}]
            draft, raw, u = self._call_llm(network, messages)
            for k in usage:
                usage[k] += u[k]
            issues = guardrails.check(network, draft, self.forbidden, source)
            if issues:  # une seule régénération, avec le retour des garde-fous
                attempts = 2
                messages += [
                    {"role": "assistant", "content": raw},
                    {"role": "user", "content": "Corrige ces problèmes et renvoie la version complète :\n- " + "\n- ".join(issues)},
                ]
                draft, raw, u = self._call_llm(network, messages)
                for k in usage:
                    usage[k] += u[k]
                issues = guardrails.check(network, draft, self.forbidden, source)

        return {
            "network": network,
            "draft": draft,
            "issues": issues,
            "attempts": attempts,
            "few_shots": [{"source": s["source"], "score": s["score"]} for s in shots],
            "usage": usage,
            "seconds": round(time.time() - t0, 1),
        }

    def generate_all(self, text_or_url: str) -> dict:
        source = fetch_source(text_or_url)
        topic = source[:500]
        context = self.rag.brand_context(topic)
        with ThreadPoolExecutor(max_workers=3) as pool:
            results = list(pool.map(lambda n: self.generate_one(n, source, topic), NETWORKS))
        return {
            "mock": MOCK,
            "model": "mode démo (réponses préenregistrées)" if MOCK else f"{MODEL} (Ollama, local)",
            "source": source,
            "context": [{"source": c["source"], "score": c["score"], "text": c["text"]} for c in context],
            "results": {r["network"]: r for r in results},
        }
