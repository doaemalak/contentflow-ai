# ContentFlow AI

**Automatisation de la génération, de l'adaptation multi-plateforme et de la planification de contenus Social Media par LLM et RAG.**

Une idée brute devient trois publications prêtes à valider (LinkedIn, X, Instagram), rédigées dans la voix de la marque par un modèle de langage **local**. Un humain garde toujours le dernier mot avant publication.

Projet réalisé dans le cadre du cours d'IA générative textuelle par **Moumen Doae Malak & Laachir Haddi**.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.141-009688?logo=fastapi&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-qwen2.5%3A7b-000000)
![ChromaDB](https://img.shields.io/badge/RAG-ChromaDB-FF6B5B)
![n8n](https://img.shields.io/badge/n8n-2.48-EA4B71?logo=n8n&logoColor=white)

![Interface de la démo ContentFlow AI](assets/demo_poster.png)

---

## Le problème

Une même annonce doit être réécrite pour chaque réseau social : accroche et ton professionnel sur LinkedIn, 280 caractères sur X, légende et hashtags sur Instagram. Résultat : du temps perdu, un ton qui varie, et des textes « génériques IA » quand on utilise un chatbot sans contexte.

**Notre question :** peut-on automatiser cette adaptation sans perdre la voix de la marque ni le contrôle humain ?

## La solution

| Étape | Ce qui se passe |
|---|---|
| 1. Entrée | Une idée brute, le lien d'un article ou une ligne ajoutée dans Google Sheets |
| 2. RAG brand voice | Recherche par similarité de sens dans la charte éditoriale et les posts déjà validés (embeddings `multilingual-e5` + ChromaDB) |
| 3. Trois agents | Un agent par réseau, chacun avec son prompt système, des exemples few-shot et un **schéma JSON imposé** |
| 4. Garde-fous | Vérifiés par du code : mots interdits, 280 caractères par tweet, nombre de hashtags, dates ou prix absents de la source |
| 5. Validation humaine | Valider, rejeter ou régénérer chaque version avant toute publication |

Le pipeline existe en **deux versions** :

- **une démo Python** avec une interface web, pour montrer l'implémentation technique ;
- **un workflow n8n** importable, pour une équipe qui veut l'utiliser sans coder.

## Démonstration

La vidéo [`ContentFlow_AI_demo.mp4`](ContentFlow_AI_demo.mp4) (1 min 08, sous-titrée) montre le parcours complet avec de **vraies générations** par Ollama. Les deux temps d'attente sont accélérés ×10, avec un compteur du temps réel.

## Démarrage rapide (démo Python)

**Prérequis :** Python 3.10+, et [Ollama](https://ollama.com/download) pour la génération réelle.

```powershell
ollama pull qwen2.5:7b

cd demo
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn app:app --port 8765
```

Ouvrir http://localhost:8765, saisir une idée, puis cliquer sur **Générer les 3 versions**.

- **Avec Ollama lancé** : génération réelle et locale, sans clé API ni coût. Le bandeau vert « En direct · qwen2.5:7b » l'indique. Compter environ 1 minute pour les 3 versions avec une carte graphique de 6 Go.
- **Sans Ollama** : la démo passe en mode démo. Le RAG et les garde-fous tournent réellement, seules les réponses du modèle sont préenregistrées.
- Le premier lancement télécharge le modèle d'embeddings (environ 470 Mo).

| Variable (fichier `demo/.env`) | Rôle | Défaut |
|---|---|---|
| `OLLAMA_HOST` | Adresse du serveur Ollama | `http://localhost:11434` |
| `CONTENTFLOW_MODEL` | Modèle Ollama | `qwen2.5:7b` |
| `CONTENTFLOW_MOCK` | `1` force le mode démo | — |

Pour adapter la démo à une autre marque, il suffit de modifier les 3 fichiers de [`demo/knowledge_base/`](demo/knowledge_base/).

## L'automatisation n8n

![Schéma de l'architecture](livrables_automatisation/02_schema_architecture.png)

**Chaîne :** nouvelle ligne dans Google Sheets → récupération de l'article (si lien) → contexte brand voice → 3 agents Ollama avec parseur JSON → validation dans Slack (« Send and Wait ») → publication sur LinkedIn et mise à jour du statut dans la feuille.

Pour l'installer, importer [`n8n/contentflow_workflow.json`](n8n/contentflow_workflow.json) dans n8n (**Workflows → Import from File**), puis suivre le [guide d'installation](livrables_automatisation/01_README_guide_installation.pdf) et le [registre des credentials](livrables_automatisation/05_registre_credentials_variables.pdf).

Le fichier JSON ne contient **aucun secret** : chaque utilisateur crée ses propres connexions (Google Sheets, Ollama, Slack, LinkedIn).

> La partie IA du workflow (de l'idée jusqu'au message assemblé) a été importée et exécutée avec succès dans n8n 2.48.6. Les nœuds Google Sheets, Slack et LinkedIn demandent des comptes connectés et seront vérifiés lors du test de transférabilité.

## Livrables

| Document | Contenu |
|---|---|
| [Présentation](ContentFlow_AI.pptx) | 9 slides avec notes d'orateur et vidéo intégrée |
| [Script oral](script_oral/ContentFlow_AI_script_oral.pdf) | Texte slide par slide (≈ 8 min), questions-réponses, check-list |
| [Guide d'installation](livrables_automatisation/01_README_guide_installation.pdf) | Installation et utilisation du workflow et de la démo |
| [Schéma de l'architecture](livrables_automatisation/02_schema_architecture.png) | Déclencheur → traitement → IA → intégrations → résultat, avec les données échangées |
| [Environnement technique](livrables_automatisation/03_environnement_technique.pdf) | Système, logiciels, versions, configuration minimale |
| [Dépendances](livrables_automatisation/04_dependances.pdf) | Nœuds n8n, services utilisés, paquets Python |
| [Registre des credentials](livrables_automatisation/05_registre_credentials_variables.pdf) | Identifiants, droits requis, étapes de création, variables |
| [Test de transférabilité](livrables_automatisation/06_test_transferabilite.pdf) | Protocole, fiche d'observation, questionnaire |
| [Guide du test](livrables_automatisation/07_guide_test_transferabilite.pdf) | Organisation du test et rédaction de la réflexion |
| [Consignes du testeur](livrables_automatisation/08_consignes_testeur.pdf) | Document à remettre à la personne qui teste |

L'archive [`ContentFlow_AI_livrables_automatisation.zip`](ContentFlow_AI_livrables_automatisation.zip) regroupe les livrables à transmettre au testeur.

## Structure du dépôt

```
├── ContentFlow_AI.pptx            Présentation
├── ContentFlow_AI_demo.mp4        Vidéo de démonstration
├── demo/                          Démo Python
│   ├── app.py                     API FastAPI et page web
│   ├── pipeline.py                Source → RAG → 3 agents Ollama → garde-fous
│   ├── rag.py                     Embeddings multilingual-e5 + ChromaDB
│   ├── prompts.py                 Prompts système et schémas JSON par réseau
│   ├── guardrails.py              Vérifications après génération
│   ├── knowledge_base/            Charte, mots interdits, posts validés
│   └── static/                    Interface (HTML, CSS, JavaScript)
├── n8n/                           Workflow n8n exporté
├── livrables_automatisation/      Documents PDF et copie autonome de la démo
├── script_oral/                   Script de la présentation
└── assets/                        Captures de l'interface
```

## Limites

- **Hallucinations** : un modèle de 7 milliards de paramètres invente parfois une date ou un lieu. Les garde-fous le détectent et l'humain tranche, mais le risque n'est pas supprimé.
- **Matériel** : aucun coût d'API, mais une carte graphique est conseillée. Sans GPU, la génération prend plusieurs minutes.
- **Validation humaine** : elle est volontairement obligatoire, pour garder la responsabilité éditoriale.

## Auteurs

**Moumen Doae Malak** et **Laachir Haddi**. La marque « Atelier Nova » utilisée dans les exemples est fictive.
