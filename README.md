# ContentFlow AI

Automatisation de la génération, de l'adaptation multi-plateforme et de la planification de contenus Social Media par LLM et RAG.

| Fichier | Rôle |
|---|---|
| `ContentFlow_AI.pptx` | Présentation de 9 slides, avec notes d'orateur (environ 8 min) |
| `demo/` | Démo Python : FastAPI, RAG (embeddings multilingual-e5 + ChromaDB), Ollama (qwen2.5:7b en local), page web de validation |
| `n8n/contentflow_workflow.json` | Le même pipeline en no-code, à importer dans n8n |
| `ContentFlow_AI_demo.mp4` | Vidéo de la démo : intégrée dans la slide 7, et ouverte par le lien du Plan B, qui pointe vers son emplacement actuel sur cet ordinateur (ne pas la déplacer) |
| `assets/demo_interface.png` | Capture haute résolution de l'interface |

## Lancer la démo

```powershell
cd demo
pip install -r requirements.txt
python -m uvicorn app:app --port 8765
```

Puis ouvrir http://localhost:8765. Le premier lancement télécharge le modèle d'embeddings (environ 470 Mo) ; ensuite, la démo fonctionne hors ligne.

- **Avec Ollama** (lancé, modèle installé avec `ollama pull qwen2.5:7b`) : génération réelle et locale. Le bandeau devient vert et chaque carte affiche le temps et les tokens. Modèle modifiable avec `CONTENTFLOW_MODEL`.
- **Sans Ollama**, la démo démarre en mode démo : le RAG et les garde-fous tournent réellement, seules les réponses du LLM sont préenregistrées. Le bandeau jaune l'indique.
- **Forcer le mode démo** (plan B si le réseau tombe pendant la soutenance) : `$env:CONTENTFLOW_MOCK="1"` avant de lancer uvicorn.
- **Lancer une génération dès l'ouverture** : `http://localhost:8765/?auto=Votre idée`.

### Ce que fait le pipeline

1. **Entrée** : idée brute ou URL (le texte de l'article est extrait).
2. **RAG** (`rag.py`) : la charte et les posts validés de `knowledge_base/` sont indexés dans ChromaDB. On récupère les 3 règles de charte et les 2 posts du réseau ciblé les plus proches du sujet, par similarité de sens.
3. **3 agents en parallèle** (`pipeline.py`, `prompts.py`) : un prompt système et un schéma JSON par réseau. La sortie structurée est imposée au modèle par le paramètre `format` d'Ollama (schéma JSON).
4. **Garde-fous** (`guardrails.py`) : mots interdits, 280 caractères par tweet, nombre de hashtags, dates et prix absents de la source. En cas d'échec, une seule régénération avec la liste des erreurs.
5. **Validation humaine** : Valider, Rejeter ou Régénérer sur chaque carte. Le statut est enregistré dans `drafts.csv`, qui joue le rôle de Google Sheets.

Pour adapter la démo à une autre marque, il suffit de modifier les 3 fichiers de `demo/knowledge_base/`.

## Importer le workflow n8n

Dans n8n : **Workflows → Import from File** → `n8n/contentflow_workflow.json`. Ensuite, configurer :

- les identifiants **Google Sheets** (déclencheur et mise à jour). La feuille « Idées » doit avoir les colonnes `sujet`, `lien` et `statut` ;
- le credential **Ollama** (URL `http://host.docker.internal:11434` si n8n tourne dans Docker) sur les 3 nœuds « Ollama » ;
- les identifiants **Slack** et le canal `#validation-contenus` ;
- les identifiants **LinkedIn** et votre profil dans le nœud « Publier sur LinkedIn ».

Chaîne : nouvelle ligne Google Sheets → récupération de l'article si un lien est présent → contexte brand voice → 3 agents LLM avec parseur JSON → regroupement → validation Slack (« Send and Wait ») → publication sur LinkedIn et statut « publié », ou statut « rejeté ».

Le guide pas à pas, le schéma d'architecture, le registre des credentials et le protocole du test de transférabilité sont dans `livrables_automatisation/` (archive : `ContentFlow_AI_livrables_automatisation.zip`).

## Vidéo de démonstration

`ContentFlow_AI_demo.mp4` (1 min 08, 1440×900, sous-titrée en français) montre le parcours complet avec de vraies générations par Ollama (qwen2.5:7b). Les deux temps d'attente sont accélérés ×10, avec un compteur du temps réel.

Pour la réenregistrer, par exemple avec de vraies réponses d'Ollama : lancer le serveur, puis

```powershell
npm install playwright-core
node demo/record_demo.js "C:\chemin\vers\un\dossier"
```

Le script pilote Chrome, écrit `demo_raw.webm` dans ce dossier, et la conversion en MP4 se fait avec ffmpeg.
