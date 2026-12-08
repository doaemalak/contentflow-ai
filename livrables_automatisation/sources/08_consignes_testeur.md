# ContentFlow AI — Consignes pour le testeur

Merci d'accepter de tester notre projet !

**ContentFlow AI** est une automatisation : quand on ajoute une idée dans une feuille Google Sheets, un modèle d'intelligence artificielle installé sur l'ordinateur rédige trois publications (LinkedIn, X, Instagram). Elles sont envoyées dans Slack pour validation, puis la version LinkedIn est publiée.

> **Ce n'est pas vous qu'on évalue, ce sont nos explications.** Si vous bloquez, c'est que notre documentation n'est pas assez claire, et c'est exactement ce que nous voulons découvrir. Il n'y a pas de mauvaise réponse.

## Votre mission

**Avec uniquement les documents du dossier, installez l'automatisation sur votre ordinateur et faites publier une idée de post.**

## Avant le jour du test (environ 30 minutes, surtout du téléchargement)

1. Installer **Docker Desktop** : https://www.docker.com/products/docker-desktop/ puis le lancer une fois.
2. Installer **Ollama** : https://ollama.com/download
3. Ouvrir un terminal (PowerShell sur Windows, Terminal sur Mac) et taper :
   `ollama pull qwen2.5:7b`
   Le téléchargement fait environ 4,7 Go. Si votre ordinateur a 8 Go de RAM ou moins, utilisez plutôt `ollama pull qwen2.5:3b`.
4. Vérifier que vous avez :
    - un compte **Google** (Gmail) ;
    - un espace de travail **Slack** (sinon, en créer un gratuitement sur https://slack.com) ;
    - un compte **LinkedIn**.
5. Prévoir **2 heures** sans interruption.

Notez ce qui s'est bien ou mal passé pendant ces installations : on vous le demandera.

## Le jour du test

1. Ouvrir le dossier `ContentFlow_AI_livrables_automatisation` (décompresser le zip).
2. Commencer par lire **`01_README_guide_installation.pdf`**, puis le suivre.
3. Pour créer les connexions (Google, Ollama, Slack, LinkedIn), utiliser **`05_registre_credentials_variables.pdf`**.
4. Le schéma **`02_schema_architecture.png`** montre comment tout s'enchaîne.

### Pendant le test
- **Réfléchissez à voix haute** : dites ce que vous cherchez, ce que vous comprenez ou pas. C'est très utile pour nous.
- L'observateur ne vous aidera pas. Si vous êtes bloqué **plus de 10 minutes** sur la même étape, vous pouvez demander **un indice**.
- Si un message d'erreur apparaît, lisez-le à voix haute et essayez de vous débrouiller avec les documents.
- Vous pouvez faire une pause quand vous voulez.

### Protéger votre compte LinkedIn
Avant de commencer, choisissez avec l'observateur :
- soit de publier en visibilité **« Relations »** seulement (`CONNECTIONS` dans le nœud « Publier sur LinkedIn ») ;
- soit de **désactiver** le nœud « Publier sur LinkedIn » (clic droit → *Deactivate*). Le test s'arrête alors à la validation dans Slack et à la mise à jour de la feuille.

### Vos identifiants restent à vous
- Ne communiquez **jamais** vos mots de passe, clés ou jetons à l'observateur, et ne les montrez pas en capture d'écran.
- Vous créez vos propres connexions : nous n'avons pas accès à vos comptes.
- À la fin, vous pourrez supprimer tout ce qui a été créé pour le test (app Slack, app LinkedIn, projet Google Cloud).

## Le test est terminé quand…

- un message avec trois propositions de posts est arrivé dans votre canal Slack ;
- vous avez cliqué sur **Valider** (ou **Rejeter**) ;
- la colonne `statut` de votre feuille affiche `publié` (ou `rejeté`).

Si vous n'y arrivez pas, ce n'est pas un échec : dites simplement à l'observateur où vous vous êtes arrêté.

## Après le test (15 minutes)

1. Remplir le **questionnaire** à la fin de `06_test_transferabilite.pdf` (6 notes de 1 à 5, et 3 questions courtes).
2. Répondre à quelques questions de l'observateur sur votre expérience.
3. Dire si vous acceptez d'être cité (avec votre prénom ou de façon anonyme).

**Merci beaucoup pour votre aide !**
