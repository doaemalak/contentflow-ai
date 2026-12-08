# ContentFlow AI — Registre des credentials et des variables

> **Aucun secret n'est contenu dans `contentflow_workflow.json`.** Les nœuds font référence à des credentials marqués `CHANGER`, à recréer sur chaque nouvelle machine. n8n stocke ensuite les secrets chiffrés dans sa base locale ; ils ne sortent jamais dans un export de workflow.
> Ne jamais envoyer une clé API par e-mail ou dans un document partagé : chaque utilisateur crée ses propres identifiants.

## 1. Vue d'ensemble

| # | Service | Credential n8n | Type d'identifiant | Droits requis | Nœuds concernés |
|---|---|---|---|---|---|
| 1 | Google Sheets (lecture) | Google Sheets Trigger OAuth2 API | OAuth 2.0 (Client ID + Client Secret) | `spreadsheets.readonly`, `drive.readonly` (lister et surveiller la feuille) | Nouvelle idée (Google Sheets) |
| 2 | Google Sheets (écriture) | Google Sheets OAuth2 API | OAuth 2.0 (le même client Google peut servir) | `spreadsheets`, `drive.file` | Statut : publié, Statut : rejeté |
| 3 | Ollama (modèle local) | Ollama API | URL de base, sans secret (`http://host.docker.internal:11434`) | Accès réseau de n8n au port 11434 ; modèle `qwen2.5:7b` installé | Ollama (LinkedIn), Ollama (X), Ollama (Instagram) |
| 4 | Slack | Slack API | Bot User OAuth Token (`xoxb-...`) | `chat:write`, `channels:read`, `groups:read`, `users:read` | Validation humaine (Slack) |
| 5 | LinkedIn | LinkedIn OAuth2 API | OAuth 2.0 (Client ID + Client Secret) | `openid`, `profile`, `w_member_social` | Publier sur LinkedIn |

Dans n8n, les champs de droits (« scopes ») sont en général préremplis : il suffit de coller le Client ID et le Client Secret, puis de cliquer **Sign in with ...**.

**URL de redirection OAuth** : chaque credential OAuth affiche dans n8n une *OAuth Redirect URL*, du type
`http://localhost:5678/rest/oauth2-credential/callback`. Il faut la copier dans la console du fournisseur (Google, LinkedIn). Elle change si n8n tourne à une autre adresse.

## 2. Étapes de création sur une nouvelle machine

### 2.1 Google Sheets (credentials 1 et 2)

1. Aller sur https://console.cloud.google.com → créer un projet (ex. `contentflow`).
2. **APIs & Services → Library** : activer **Google Sheets API** et **Google Drive API**.
3. **OAuth consent screen** (ou « Google Auth Platform ») : type **External**, nom de l'app, e-mail de contact. Laisser en mode **Testing** et ajouter son adresse Gmail dans **Test users**.
4. **Credentials → Create credentials → OAuth client ID** : type **Web application**. Dans *Authorized redirect URIs*, coller l'URL de redirection affichée par n8n.
5. Copier le **Client ID** et le **Client Secret**.
6. Dans n8n, créer **Google Sheets Trigger OAuth2 API**, coller les deux valeurs, cliquer **Sign in with Google** et accepter. Recommencer avec **Google Sheets OAuth2 API** (mêmes valeurs).

> En mode Testing, Google refuse toute adresse non listée dans *Test users* (« Access blocked »). Le jeton de rafraîchissement expire au bout de 7 jours : il faut alors se reconnecter dans n8n.

### 2.2 Ollama (credential 3)

1. Installer Ollama (https://ollama.com/download) puis télécharger le modèle : `ollama pull qwen2.5:7b`.
2. Dans n8n, créer **Ollama API**, le nommer « Ollama local ».
3. **Base URL** : `http://host.docker.internal:11434` si n8n tourne dans Docker, `http://localhost:11434` s'il est lancé avec `npx n8n`.
4. Cliquer **Save** : n8n teste la connexion. Aucune clé ni aucun compte n'est nécessaire.

> Si n8n tourne sur une autre machine qu'Ollama, lancer Ollama avec `OLLAMA_HOST=0.0.0.0` et utiliser l'adresse IP de cette machine.

### 2.3 Slack (credential 4)

1. Aller sur https://api.slack.com/apps → **Create New App → From scratch**, choisir l'espace de travail.
2. **OAuth & Permissions → Bot Token Scopes** : ajouter `chat:write`, `channels:read`, `groups:read`, `users:read`.
3. **Install to Workspace**, puis copier le **Bot User OAuth Token** (`xoxb-...`).
4. Dans Slack, créer le canal `#validation-contenus` et y taper `/invite @NomDeLApp`.
5. Dans n8n, créer **Slack API** (méthode *Access Token*) et coller le jeton.

> Le bouton **Valider** du message Slack ouvre une adresse de n8n dans le navigateur. Avec n8n en local, il ne fonctionne que sur la machine qui héberge n8n. Pour valider depuis un téléphone, utiliser n8n Cloud ou définir `WEBHOOK_URL` avec une adresse publique.

### 2.4 LinkedIn (credential 5)

1. Aller sur https://www.linkedin.com/developers/apps → **Create app**. LinkedIn exige d'associer l'app à une **page entreprise** : en créer une de test si besoin.
2. Onglet **Products** : ajouter **Share on LinkedIn** et **Sign In with LinkedIn using OpenID Connect** (validation immédiate).
3. Onglet **Auth** : copier le **Client ID** et le **Primary Client Secret**. Dans *Authorized redirect URLs*, ajouter l'URL de redirection affichée par n8n.
4. Dans n8n, créer **LinkedIn OAuth2 API**, coller les valeurs, cliquer **Connect my account** et accepter.
5. Dans le nœud **Publier sur LinkedIn**, choisir ce credential puis sélectionner son profil dans **Person** (remplace `VOTRE_ID_PERSONNE_LINKEDIN`).

> Publier au nom d'une page entreprise demande un autre produit, *Community Management API*, soumis à validation par LinkedIn. Le workflow publie donc au nom de la personne connectée.

## 3. Variables à modifier dans le workflow

| Variable | Valeur dans le fichier | Où la changer | Exemple |
|---|---|---|---|
| URL de la feuille | `https://docs.google.com/spreadsheets/d/VOTRE_ID_DE_FEUILLE` | Nouvelle idée, Statut : publié, Statut : rejeté → *Document* | URL copiée depuis le navigateur |
| Onglet | `Idées` | mêmes nœuds → *Sheet* | `Idées` |
| Colonnes | `sujet`, `lien`, `statut` (+ `row_number`, géré par n8n) | ligne 1 de la feuille | — |
| Fréquence de vérification | chaque minute | Nouvelle idée → *Poll Times* | toutes les 5 minutes |
| Modèle | `qwen2.5:7b` | les 3 nœuds Ollama → *Model* | `qwen2.5:3b` (machine sans GPU), `qwen2.5:14b` (plus de qualité) |
| Taille du contexte | 4096 tokens | les 3 nœuds Ollama → *Options* → *Context Length* | 8192 si la carte graphique a plus de mémoire |
| Canal de validation | `#validation-contenus` | Validation humaine (Slack) → *Channel* | `#marketing` |
| Profil LinkedIn | `VOTRE_ID_PERSONNE_LINKEDIN` | Publier sur LinkedIn → *Person* | choisi dans la liste |
| Visibilité du post | `PUBLIC` | Publier sur LinkedIn → *Additional fields* | `CONNECTIONS` pour tester discrètement |
| Charte, mots interdits, exemples | Marque fictive « Atelier Nova » | Contexte brand voice (RAG) → code JavaScript | votre propre charte |

## 4. Variables de la démo Python (`demo_python/.env`)

| Variable | Obligatoire | Rôle |
|---|---|---|
| `OLLAMA_HOST` | Non | Adresse d'Ollama (défaut : `http://localhost:11434`). Si Ollama ne répond pas, la démo passe en mode démo |
| `CONTENTFLOW_MODEL` | Non | Modèle Ollama (défaut : `qwen2.5:7b`) |
| `CONTENTFLOW_MOCK` | Non | `1` force le mode démo même avec une clé |

## 5. Checklist de transfert

- [ ] n8n installé et accessible sur http://localhost:5678
- [ ] Ollama lancé, modèle `qwen2.5:7b` téléchargé
- [ ] Feuille Google « Idées » créée avec les colonnes `sujet`, `lien`, `statut`
- [ ] 5 credentials créés et testés (bouton **Test** ou connexion réussie)
- [ ] Workflow importé, credentials associés à chaque nœud (plus aucun « CHANGER »)
- [ ] URL de la feuille remplacée dans les 3 nœuds Google Sheets
- [ ] App Slack invitée dans le canal
- [ ] Une exécution de test réussie, puis le workflow activé
