"""Brouillons préenregistrés pour le mode démo (sans clé API ou sans réseau).

Le RAG et les garde-fous tournent réellement ; seul l'appel au LLM est simulé.
"""


def _short(topic: str) -> str:
    first = topic.strip().split("\n")[0].split(". ")[0]
    first = first.rstrip(".")
    return (first[:140] + "…") if len(first) > 140 else first


def draft(network: str, topic: str) -> dict:
    sujet = _short(topic)
    if network == "linkedin":
        return {
            "hook": "Votre équipe réécrit-elle le même message trois fois par semaine ?\n\nUne fois pour LinkedIn, une fois pour X, une fois pour Instagram.",
            "corps": (
                f"Le sujet du jour : {sujet}.\n\n"
                "Ce que nous avons mis en place :\n"
                "→ Une seule source : une idée ou un article.\n"
                "→ Trois versions adaptées : LinkedIn, X et Instagram, chacune avec ses codes.\n"
                "→ Une validation humaine en un clic avant toute publication.\n\n"
                "Le ton reste celui de la marque, parce que le modèle s'appuie sur nos anciens posts validés et sur notre charte.\n\n"
                "L'IA prépare. L'humain décide."
            ),
            "cta": "Combien de temps votre équipe passe-t-elle à adapter vos contenus ?",
            "hashtags": ["#IA", "#SocialMedia", "#Automatisation", "#PME"],
        }
    if network == "x":
        return {
            "type": "thread",
            "tweets": [
                f"{sujet} : une seule idée, trois réseaux, trois codes différents. On a automatisé l'adaptation. 🧵",
                "1/ Le pipeline lit la source, retrouve nos posts validés et notre charte (RAG), puis rédige une version par réseau.",
                "2/ Des garde-fous vérifient les longueurs et bannissent les clichés. Un humain valide avant publication. #IA #SocialMedia",
            ],
        }
    return {
        "legende": (
            "Une idée le matin, trois posts prêts à valider à midi ✨\n\n"
            f"{sujet}. Notre assistant adapte le message à chaque réseau, dans le ton de la marque. "
            "Vous gardez toujours le dernier mot.\n\n"
            "Et vous, quel contenu aimeriez-vous ne plus réécrire ? Dites-le-nous en commentaire 👇"
        ),
        "hashtags": ["#ia", "#socialmedia", "#automatisation", "#pme", "#marketingdigital", "#contenu",
                     "#productivité", "#communication", "#entrepreneuriat", "#intelligenceartificielle", "#brandcontent"],
        "prompt_visuel": "Illustration plate d'un bureau lumineux : une feuille d'idée au centre se divise en trois cartes (profil professionnel, fil de messages courts, grille de photos). Personnage souriant qui valide d'un geste. Palette bleu nuit et corail, style éditorial épuré, sans texte.",
    }
