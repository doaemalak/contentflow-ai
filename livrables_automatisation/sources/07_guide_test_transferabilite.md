# ContentFlow AI — Guide du test de transférabilité

Ce guide explique, étape par étape, comment organiser le test avec un ami, comment l'observer, puis comment rédiger la réflexion demandée. **Tout ce qui sera écrit dans la réflexion doit venir de ce qui s'est réellement passé pendant le test** : durées mesurées, erreurs vues, phrases du testeur, captures d'écran.

> **Le principe du test** : une personne qui n'a pas participé au projet doit réussir à installer et utiliser l'automatisation **seule**, avec uniquement nos documents. Chaque fois qu'elle bloque, c'est un manque dans la documentation : c'est exactement ce que le test doit révéler.

## Vue d'ensemble

| Étape | Qui | Quand | Durée |
|---|---|---|---|
| 1. Faire notre propre test complet | Nous | 3 jours avant au plus tard | 1 h 30 |
| 2. Choisir le testeur et fixer la séance | Nous | 3 jours avant | 10 min |
| 3. Envoyer les documents | Nous | La veille | 10 min |
| 4. Séance de test, avec observation | Le testeur, observé par nous | Jour J | 1 h 30 à 2 h |
| 5. Questionnaire et entretien | Le testeur, puis nous | Juste après | 15 min |
| 6. Corriger la documentation | Nous | Le lendemain | 1 h |
| 7. Rédiger la réflexion | Nous | Le lendemain | 1 h 30 |

---

## Étape 1 — Faire notre propre test complet (obligatoire avant tout)

Le workflow n'a été testé que jusqu'à l'assemblage des brouillons : les nœuds Google Sheets, Slack et LinkedIn n'ont jamais tourné avec de vrais comptes. Si nous laissons un bug, le test de l'ami échouera à cause du workflow et non de la documentation. Avant de l'inviter :

- [ ] Suivre nous-mêmes `01_README_guide_installation.pdf`, du début à la fin, sur notre machine.
- [ ] Créer les 5 connexions avec `05_registre_credentials_variables.pdf` (Google ×2, Ollama, Slack, LinkedIn).
- [ ] Ajouter une idée dans la feuille et vérifier : message dans Slack → clic sur **Valider** → post sur LinkedIn (visibilité « Relations » pour rester discret) → `statut = publié` dans la feuille.
- [ ] Refaire avec **Rejeter** : rien n'est publié, `statut = rejeté`.
- [ ] Si une étape échoue : corriger le workflow ou le guide **avant** le test, et noter le problème (il servira dans la réflexion, partie « ce que notre propre essai a révélé »).
- [ ] Mettre à jour le zip `ContentFlow_AI_livrables_automatisation.zip` si des fichiers ont changé.

## Étape 2 — Choisir le testeur et préparer la séance

**Le bon testeur** : un ami, un camarade d'une autre filière ou un membre de la famille, qui n'a **pas** travaillé sur le projet. L'idéal est quelqu'un qui sait utiliser un ordinateur mais ne connaît pas n8n.

**Ce dont il a besoin** (à lui demander à l'avance) :

| Besoin | Pourquoi | Si ce n'est pas possible |
|---|---|---|
| Un ordinateur portable ou fixe, 16 Go de RAM conseillés | n8n et le modèle local tournent dessus | Avec 8 Go : utiliser le modèle `qwen2.5:3b` |
| Idéalement une carte graphique NVIDIA (6 Go) | Génération en 30 s au lieu de plusieurs minutes | Sans GPU : ça marche, mais c'est plus lent. Le noter dans l'observation |
| Environ 10 Go libres sur le disque | Docker, n8n, modèle Ollama | — |
| Un compte Google (Gmail) | Feuille « Idées » et connexion OAuth | Obligatoire |
| Un espace de travail Slack | Validation humaine | En créer un gratuitement sur slack.com (2 minutes) |
| Un compte LinkedIn | Publication | Peut créer une page entreprise de test ; ou on désactive le nœud LinkedIn (voir plus bas) |
| Droit d'installer des logiciels | Docker Desktop, Ollama | Obligatoire |
| 2 heures disponibles | Durée du test | — |

**Conseil pour gagner du temps le jour J** : lui demander d'installer **à l'avance** Docker Desktop et Ollama, puis de lancer `ollama pull qwen2.5:7b` (4,7 Go à télécharger). Noter qu'il l'a fait avant : ce n'est pas compté dans la durée du test, mais on lui demande comment ça s'est passé.

**Sur place ou à distance ?**
- **Sur place** (recommandé) : on s'assoit à côté, on regarde sans toucher l'ordinateur.
- **À distance** : appel vidéo avec partage d'écran (Google Meet, Discord, Teams), et on lui demande de **réfléchir à voix haute**.

**Protéger son compte LinkedIn** : avant de commencer, choisir avec lui l'une de ces options et la noter :
1. visibilité du post réglée sur `CONNECTIONS` dans le nœud « Publier sur LinkedIn » ;
2. ou nœud « Publier sur LinkedIn » désactivé (clic droit → *Deactivate*) : le test s'arrête alors au clic sur « Valider » dans Slack et à la mise à jour de la feuille.

## Étape 3 — Envoyer les documents

**À envoyer** (par Google Drive, WeTransfer ou clé USB) :
- le zip `ContentFlow_AI_livrables_automatisation.zip` ;
- le document `08_consignes_testeur.pdf` (déjà inclus dans le zip, mais l'envoyer aussi à part pour qu'il le lise d'abord).

**À ne jamais envoyer** : nos mots de passe, nos jetons Slack, nos identifiants Google ou LinkedIn. Il crée **ses propres** connexions : c'est justement ce qu'on teste.

**Message type à lui envoyer** :

> Salut ! Merci d'accepter de tester notre projet. Je t'envoie un dossier zip et un document de consignes. Le but est de voir si tu arrives à installer notre automatisation **seul**, juste avec nos documents. Ce n'est pas toi qu'on évalue, ce sont nos explications : si tu bloques, c'est notre faute, et c'est utile pour nous. Avant le jour J, peux-tu installer Docker Desktop et Ollama, puis taper `ollama pull qwen2.5:7b` dans un terminal ? Prévois 2 heures. Merci !

## Étape 4 — La séance de test

### Avant de commencer (5 minutes)
- [ ] Ouvrir `06_test_transferabilite.pdf`, imprimé ou à côté, pour remplir la **fiche d'observation**.
- [ ] Préparer un chronomètre (téléphone) et de quoi prendre des notes.
- [ ] Lui demander la permission de faire des **captures d'écran** (ou d'enregistrer l'écran) : ce seront les preuves du test.
- [ ] Rappeler la consigne en une phrase : *« Avec ces documents, installe l'automatisation et fais publier une idée de post. Je ne peux pas t'aider, sauf si tu bloques plus de 10 minutes. »*
- [ ] Noter : date, heure de début, système (Windows/macOS), RAM, carte graphique, comment n8n est lancé.

### Pendant le test : les règles de l'observateur
1. **Ne pas toucher l'ordinateur.**
2. **Ne pas expliquer**, ne pas montrer du doigt, ne pas dire « c'est là ».
3. **Chronométrer chaque étape** de la fiche (heure de début et de fin).
4. **Noter mot pour mot** ses hésitations et ses commentaires (« je ne comprends pas ce que veut dire *Base URL* »).
5. **Noter chaque message d'erreur** exactement, avec le nœud concerné. Faire une capture.
6. **Règle des 10 minutes** : s'il est bloqué plus de 10 minutes sur la même étape, on peut donner **un indice** (pas la solution). Chaque indice est noté : *quelle étape, quel indice, après combien de minutes*.
7. Si un vrai bug du workflow apparaît (pas un problème de documentation), le noter à part.

### Ce qu'on observe à chaque étape

| Étape de la fiche | Points à surveiller |
|---|---|
| 1. Lire le README | Combien de temps avant de commencer ? Retourne-t-il souvent au guide ? |
| 2. Installer n8n | La commande Docker fonctionne-t-elle du premier coup ? Trouve-t-il http://localhost:5678 ? |
| 3. Feuille « Idées » | Respecte-t-il le nom exact de l'onglet (avec l'accent) et des colonnes ? |
| 4. Credential Google | Le plus long en général : projet Google Cloud, APIs, écran de consentement, utilisateurs test, URL de redirection |
| 5. Ollama | Le modèle répond-il ? Trouve-t-il la bonne Base URL (`host.docker.internal`) ? |
| 6. Credential Slack | Création de l'app, droits du bot, invitation dans le canal |
| 7. Credential LinkedIn | Page entreprise exigée, ajout des produits, URL de redirection |
| 8. Import du workflow | Trouve-t-il *Import from File* ? Associe-t-il chaque credential ? Remplace-t-il l'URL de la feuille partout ? |
| 9. Première exécution | Quels nœuds passent au vert ? Combien de temps prend la génération ? |
| 10. Validation Slack | Le bouton « Valider » marche-t-il ? La feuille se met-elle à jour ? |

### Les preuves à garder (captures d'écran)
- [ ] n8n ouvert sur sa machine, avec le workflow importé ;
- [ ] la liste de ses credentials (les noms seulement, **jamais** les secrets) ;
- [ ] une exécution réussie dans n8n (nœuds verts) ou l'erreur rencontrée ;
- [ ] le message de validation reçu dans Slack ;
- [ ] la feuille avec la colonne `statut` mise à jour ;
- [ ] si publié : le post LinkedIn ;
- [ ] une photo de la fiche d'observation remplie.

### Si le test échoue
Ce n'est **pas grave** : un test qui révèle un problème est un test réussi du point de vue de la méthode. Ne pas « sauver » le test en faisant les manipulations à sa place. Noter jusqu'où il est allé, pourquoi il s'est arrêté, et ce qu'il aurait fallu dans la documentation.

## Étape 5 — Juste après : questionnaire et entretien (15 minutes)

1. Lui faire remplir le **questionnaire** de `06_test_transferabilite.pdf` (6 notes de 1 à 5 et 3 questions ouvertes), **seul**, sans nous regarder.
2. Puis un court entretien. Questions à lui poser :
    - Quel moment a été le plus frustrant ? Pourquoi ?
    - Qu'est-ce qui était clair du premier coup ?
    - Y a-t-il un mot ou une étape que tu n'as pas compris ?
    - Les textes générés ressemblent-ils à de vrais posts ? Tu les publierais ?
    - Trouves-tu utile de devoir valider dans Slack avant publication ?
    - Si tu devais le réinstaller demain, combien de temps penses-tu mettre ?
3. Noter ses réponses avec ses mots. Lui demander l'autorisation de le citer (prénom ou anonyme).
4. **Le remercier.** Puis, avec lui : supprimer ou désactiver les connexions créées pour le test s'il ne veut pas les garder (app Slack, app LinkedIn, accès Google).

## Étape 6 — Corriger la documentation

Pour chaque blocage noté, décider d'une correction et l'appliquer :

| Blocage observé | Cause | Correction apportée | Fichier modifié |
|---|---|---|---|
| *(exemple de format)* | | | |

Puis régénérer les PDF concernés et le zip. Cette liste sera recopiée dans la réflexion : c'est la preuve que le test a servi.

## Étape 7 — Rédiger la réflexion

**Format conseillé** : 1 à 2 pages, en « nous », dans un document `09_reflexion_test_transferabilite.pdf`, avec 3 ou 4 captures en annexe.

**Règle d'or** : chaque affirmation s'appuie sur une observation (une durée, une erreur, une citation, une capture). Pas de phrase générale du type « le test s'est bien passé » sans chiffre derrière.

### Plan de la réflexion (à compléter avec les vrais résultats)

**1. Contexte du test**
Qui (profil du testeur, sans nom complet si il préfère), quand, sur quelle machine (système, RAM, carte graphique), à distance ou sur place, avec quels documents, quelle option LinkedIn.

**2. Résultat global**
Objectif atteint ou non ? Durée totale ? Nombre d'indices donnés ? Jusqu'à quelle étape est-il allé seul ?
*Exemple de tournure (à remplir) : « Le testeur a atteint l'étape … en … minutes, avec … indice(s). »*

**3. Ce qui a bien fonctionné**
Les étapes réussies sans aucune question, et pourquoi selon lui (citer le questionnaire).

**4. Les points de friction**
Pour les 2 ou 3 blocages principaux : ce qui s'est passé, combien de temps, la cause (documentation, outil externe, machine), et ce qu'il a dit.

**5. L'influence de l'environnement**
Différences entre sa machine et la nôtre et leurs effets : vitesse d'Ollama sans GPU, version de n8n, système, comptes.

**6. Sécurité et identifiants**
Comment s'est passée la création de ses propres connexions ? Le fait qu'aucun secret ne soit dans le JSON a-t-il compliqué ou simplifié le transfert ?

**7. Qualité du résultat**
Son avis sur les textes générés et sur la validation humaine dans Slack (avec ses notes du questionnaire).

**8. Corrections apportées**
Le tableau de l'étape 6.

**9. Ce que nous retenons**
2 ou 3 leçons sur la conception d'une automatisation transférable (par exemple : nombre de services externes, choix d'un modèle local, place de la documentation des identifiants). Ces leçons doivent découler des points 4 à 8.

## Check-list finale

- [ ] Notre propre test complet est réussi (étape 1)
- [ ] Le testeur a reçu le zip et les consignes, sans aucun de nos secrets
- [ ] La fiche d'observation est remplie, avec les durées
- [ ] Le questionnaire est rempli par le testeur
- [ ] Les captures d'écran sont enregistrées
- [ ] La documentation est corrigée et le zip régénéré
- [ ] La réflexion est rédigée à partir des observations réelles
- [ ] Les connexions de test du testeur sont supprimées s'il le souhaite
- [ ] Les formulaires du cours sont remplis et envoyés
