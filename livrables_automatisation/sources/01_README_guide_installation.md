# ContentFlow AI — Guide d'installation et d'utilisation

**Projet** : automatisation de la génération, de l'adaptation multi-plateforme et de la planification de contenus Social Media par LLM et RAG.
**Auteurs** : Moumen Doae Malak & Laachir Haddi

Une idée ajoutée dans Google Sheets devient 3 publications adaptées (LinkedIn, X, Instagram), rédigées dans le ton de la marque par un modèle de langage local (Qwen 2.5 servi par Ollama, sans clé API ni coût d'usage). Elles sont soumises à validation dans Slack, et la version LinkedIn est publiée après accord.

## Contenu du dossier

| Fichier | Rôle |
|---|---|
| `01_README_guide_installation.pdf` | Ce guide |
| `02_schema_architecture.png` | Schéma déclencheur → traitement → IA → intégrations → résultat, avec les données échangées |
| `03_environnement_technique.pdf` | Système, logiciels et versions utilisés |
| `04_dependances.pdf` | Nœuds n8n, services externes et paquets Python |
| `05_registre_credentials_variables.pdf` | Identifiants nécessaires, droits, étapes de création sur une nouvelle machine, variables à modifier |
| `06_test_transferabilite.pdf` | Protocole du test avec un ami, fiche d'observation et trame de réflexion |
| `08_consignes_testeur.pdf` | Consignes pour la personne qui teste l'installation |
| `contentflow_workflow.json` | Le workflow n8n exporté |
| `modele_feuille_idees.csv` | Modèle de la feuille Google Sheets à importer |
| `demo_python/` | Version Python de démonstration (facultative, fonctionne sans aucun compte) |

---

## Partie A — Le workflow n8n (l'automatisation)

### 1. Installer n8n

Le plus simple est Docker (voir `03_environnement_technique.pdf`) :

```powershell
docker volume create n8n_data
docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

Ouvrir http://localhost:5678 et créer le compte propriétaire local.
Sans Docker, on peut aussi utiliser `npx n8n` (Node.js 20 ou plus) ou un compte n8n Cloud.

### 2. Installer Ollama et le modèle

1. Télécharger Ollama sur https://ollama.com/download et l'installer (Windows, macOS ou Linux).
2. Dans un terminal : `ollama pull qwen2.5:7b` (environ 4,7 Go).
3. Vérifier : `ollama run qwen2.5:7b "Bonjour"` doit répondre en quelques secondes.

Ollama écoute sur le port 11434. Depuis n8n lancé avec Docker, son adresse est `http://host.docker.internal:11434`.

### 3. Préparer la feuille Google Sheets

1. Créer une feuille Google Sheets, nommer l'onglet **`Idées`** (avec l'accent).
2. Importer `modele_feuille_idees.csv` ou écrire en ligne 1 les colonnes **`sujet`**, **`lien`**, **`statut`**.
3. Copier l'URL de la feuille.

### 4. Créer les connexions (credentials)

Dans n8n : **Overview → Credentials → Create credential**. Il en faut 5 :

| Credential n8n | Service |
|---|---|
| Google Sheets Trigger OAuth2 API | Google (déclencheur) |
| Google Sheets OAuth2 API | Google (mise à jour du statut) |
| Ollama | Modèle local (les 3 agents) |
| Slack API | Validation humaine |
| LinkedIn OAuth2 API | Publication |

Les étapes détaillées pour chaque service (création du projet Google Cloud, de l'app Slack, de l'app LinkedIn, droits requis) sont dans **`05_registre_credentials_variables.pdf`**.

### 5. Importer le workflow

1. **Workflows → Create Workflow →** menu **⋯ → Import from File** → `contentflow_workflow.json`.
2. Suivre la note jaune « Note — à configurer » sur le canevas :
   - **Nouvelle idée (Google Sheets)**, **Statut : publié**, **Statut : rejeté** : choisir le credential Google et coller l'URL de la feuille.
   - **Ollama (LinkedIn / X / Instagram)** : choisir le credential « Ollama local ». Le modèle est `qwen2.5:7b`.
   - **Validation humaine (Slack)** : choisir le credential Slack et le canal (par défaut `#validation-contenus`, à créer dans Slack, puis y inviter l'app avec `/invite @NomDeLApp`).
   - **Publier sur LinkedIn** : choisir le credential LinkedIn, puis sélectionner votre profil dans « Person ».
3. **Save**.

### 6. Tester puis activer

1. Ajouter une ligne dans la feuille, par exemple `sujet = Lancement de notre atelier IA pour les PME`, `lien` vide.
2. Dans n8n, cliquer **Test workflow** (exécution manuelle) : chaque nœud passe au vert. Les 3 agents prennent environ 30 secondes au total avec une carte graphique (plusieurs minutes sur processeur seul).
3. Dans Slack, un message apparaît avec les 3 brouillons et les boutons **Valider** / **Rejeter**.
4. Après **Valider** : le post apparaît sur LinkedIn et la colonne `statut` passe à `publié`. Après **Rejeter** : rien n'est publié et `statut = rejeté`.
5. Activer le workflow (interrupteur **Inactive → Active**) : il vérifie ensuite la feuille chaque minute.

> **Conseil pour les tests** : pour ne pas publier pour de vrai, désactiver le nœud « Publier sur LinkedIn » (clic droit → Deactivate) pendant les essais.

### Utilisation au quotidien

- Ajouter une idée = ajouter une ligne dans la feuille (`lien` facultatif : le texte de l'article sera utilisé comme source).
- Valider ou rejeter dans Slack.
- Les versions X et Instagram (avec le prompt du visuel) restent dans le message Slack, prêtes à copier.
- Pour adapter le ton à une autre marque : modifier la charte, les mots interdits et les exemples dans le nœud **Contexte brand voice (RAG)**.

### Problèmes fréquents

| Symptôme | Cause probable | Solution |
|---|---|---|
| Le déclencheur ne voit pas les nouvelles lignes | Le workflow n'est pas activé, ou mauvais onglet | Activer le workflow ; l'onglet doit s'appeler exactement `Idées` |
| `Access blocked` à la connexion Google | Compte non ajouté comme utilisateur test | Google Cloud → écran de consentement OAuth → **Test users** → ajouter l'adresse |
| Slack : `not_in_channel` | L'app n'est pas dans le canal | Dans le canal : `/invite @NomDeLApp` |
| Le clic sur « Valider » dans Slack ouvre une page introuvable | Le navigateur de la personne qui valide n'atteint pas n8n | Valider depuis la machine qui héberge n8n, ou définir la variable `WEBHOOK_URL` avec une adresse publique (voir le registre) |
| `ECONNREFUSED` sur un nœud Ollama | n8n ne joint pas Ollama | Lancer Ollama ; dans le credential, mettre `http://host.docker.internal:11434` si n8n tourne dans Docker |
| `model "qwen2.5:7b" not found` | Modèle non téléchargé | `ollama pull qwen2.5:7b` |
| Génération très lente | Le modèle ne tient pas dans la carte graphique | Utiliser `qwen2.5:3b`, ou garder le contexte à 4096 tokens |
| Erreur LinkedIn `403` | Produit « Share on LinkedIn » non ajouté à l'app | Voir le registre, section LinkedIn |

---

## Partie B — La démo Python (facultative)

Elle montre le même pipeline avec une interface web, un vrai RAG (embeddings multilingues + ChromaDB) et des garde-fous. **Aucun compte n'est nécessaire.** Si Ollama est lancé avec `qwen2.5:7b`, la génération est réelle. Sinon, la démo passe en mode démo (réponses du LLM préenregistrées, RAG et garde-fous réels).

```powershell
cd demo_python
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn app:app --port 8765
```

Ouvrir http://localhost:8765, saisir une idée, cliquer **Générer**, puis Valider / Rejeter / Régénérer chaque carte.
Le premier lancement télécharge le modèle d'embeddings (environ 470 Mo).

Le bandeau en haut à droite indique le mode : vert « En direct · qwen2.5:7b » ou jaune « Mode démo ». Pour changer de modèle : copier `.env.example` en `.env` et modifier `CONTENTFLOW_MODEL`.
