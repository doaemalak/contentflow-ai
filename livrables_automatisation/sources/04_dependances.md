# ContentFlow AI — Dépendances

## 1. Nœuds n8n utilisés par le workflow

Tous sont des nœuds **intégrés** à n8n : aucun nœud communautaire n'est à installer.

| Nœud dans le workflow | Type n8n | Version du nœud |
|---|---|---|
| Nouvelle idée (Google Sheets) | Google Sheets Trigger | 1 |
| Lien présent ? / Validé ? | If | 2 |
| Récupérer l'article | HTTP Request | 4.2 |
| Contexte brand voice (RAG), Assembler les brouillons | Code (JavaScript) | 2 |
| Agent LinkedIn / X / Instagram | Basic LLM Chain (LangChain) | 1.5 |
| Ollama (LinkedIn / X / Instagram) | Ollama Chat Model | 1 |
| Sortie JSON (LinkedIn / X / Instagram) | Structured Output Parser | 1.2 |
| Rassembler les 3 versions | Merge (3 entrées) | 3 |
| Validation humaine (Slack) | Slack, opération « Send and Wait for Response » | 2.3 |
| Publier sur LinkedIn | LinkedIn, opération « Create Post » | 1 |
| Statut : publié / Statut : rejeté | Google Sheets, opération « Update Row » | 4.5 |
| Note — à configurer | Sticky Note | 1 |

21 nœuds au total (dont la note), 22 connexions.

## 2. Services utilisés

| Service | Utilisé pour | Coût |
|---|---|---|
| Google Sheets API + Google Drive API | Lire les idées, écrire le statut | Gratuit |
| Ollama, modèle `qwen2.5:7b` (local) | Rédiger les 3 versions | Gratuit (calcul sur votre ordinateur) |
| Slack API | Envoyer les brouillons et attendre la décision | Gratuit (plan Free suffisant) |
| LinkedIn API (Share on LinkedIn) | Publier le post validé | Gratuit |
| Site web de l'article | Récupérer le texte quand un lien est fourni | — |

## 3. Démo Python (`demo_python/requirements.txt`)

| Paquet | Version testée | Rôle |
|---|---|---|
| `fastapi` | 0.141.1 | API web et service de la page |
| `uvicorn` | 0.52.1 | Serveur ASGI |
| `sentence-transformers` | 5.6.1 | Embeddings `intfloat/multilingual-e5-small` (téléchargé au premier lancement, ≈ 470 Mo) |
| `chromadb` | 1.5.9 | Base vectorielle locale (similarité cosinus) |
| `python-dotenv` | 1.2.2 | Lecture du fichier `.env` |
| `torch` (installé par sentence-transformers) | 2.13.0 | Calcul des embeddings sur CPU |

Installation : `pip install -r requirements.txt` dans un environnement virtuel Python 3.10 ou plus.
La démo appelle Ollama directement par son API HTTP locale (`/api/chat`) : aucun paquet supplémentaire n'est nécessaire.
L'interface web (HTML, CSS, JavaScript) n'a aucune dépendance : pas de npm, pas de compilation.

## 4. Logiciel et modèle de langage

| Élément | Version testée | Rôle |
|---|---|---|
| Ollama | 0.21.2 | Serveur local de modèles de langage (port 11434) |
| `qwen2.5:7b` | 4,7 Go | Modèle de rédaction des 3 agents (contexte réglé à 4096 tokens pour tenir sur une carte graphique de 6 Go) |
