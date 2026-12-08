# ContentFlow AI — Test de transférabilité

**Objectif** : vérifier qu'une personne extérieure au projet peut installer et utiliser l'automatisation sur sa propre machine, **avec seulement les documents de ce dossier** et sans notre aide.

## 1. Protocole

**Testeur** : un ami qui n'a pas participé au projet (idéalement, il connaît peu n8n).

**Ce qu'on lui remet** : le dossier `livrables_automatisation` (ou le zip), et rien d'autre. Aucune explication orale au départ.

**Déroulement**

1. Lui donner une seule consigne : *« Avec ces documents, installe l'automatisation sur ton ordinateur et fais publier une idée de post. »*
2. Il utilise ses **propres comptes** (Google, Slack, LinkedIn) et installe Ollama sur sa machine. Aucune clé payante n'est nécessaire.
   Pour ne pas publier pour de vrai : visibilité `CONNECTIONS`, ou nœud LinkedIn désactivé (le test s'arrête alors à la validation Slack).
3. Un membre de l'équipe observe sans intervenir, chronomètre chaque étape et note les blocages.
4. Règle d'aide : au bout de **10 minutes de blocage** sur une étape, on peut donner un indice. Chaque aide est notée : elle révèle un manque dans la documentation.
5. À la fin, le testeur remplit le questionnaire (section 3). Nous rédigeons ensuite la réflexion (section 4) et corrigeons les documents.

**Critères de réussite**

| Critère | Seuil |
|---|---|
| Workflow importé et exécuté jusqu'au message Slack | Obligatoire |
| Décision Valider/Rejeter reflétée dans la colonne `statut` | Obligatoire |
| Nombre d'aides orales | 2 au maximum |
| Durée totale | Moins de 90 minutes |

## 2. Fiche d'observation (à remplir pendant le test)

**Date** : ............ **Testeur** : ............ **Système** : ............ **Hébergement n8n** : Docker / npx / Cloud

| Étape | Début | Fin | Durée | Réussi sans aide ? | Blocage observé / aide donnée |
|---|---|---|---|---|---|
| 1. Lire le README, comprendre le but | | | | | |
| 2. Installer n8n | | | | | |
| 3. Créer la feuille « Idées » | | | | | |
| 4. Credential Google (projet Cloud, OAuth) | | | | | |
| 5. Installer Ollama + modèle, credential Ollama | | | | | |
| 6. Credential Slack (app, jeton, canal) | | | | | |
| 7. Credential LinkedIn (app, produits) | | | | | |
| 8. Importer le workflow et associer les credentials | | | | | |
| 9. Première exécution de test | | | | | |
| 10. Valider dans Slack → statut mis à jour | | | | | |
| **Total** | | | | | |

**Erreurs rencontrées** (message exact, nœud concerné) :

- ...
- ...

## 3. Questionnaire pour le testeur

Noter de 1 (pas du tout) à 5 (tout à fait) :

| Question | Note |
|---|---|
| Le README m'a permis de comprendre ce que fait l'automatisation | |
| Le schéma d'architecture m'a aidé à comprendre l'enchaînement | |
| Le registre des credentials était suffisant pour créer les connexions | |
| Je saurais réinstaller l'automatisation seul une seconde fois | |
| Les textes générés respectent le ton décrit dans la charte | |
| J'utiliserais cet outil pour gérer des réseaux sociaux | |

- Étape la plus difficile : ............
- Ce qui manquait dans la documentation : ............
- Suggestion d'amélioration : ............

## 4. Réflexion sur l'expérience (à rédiger après le test)

*Trame à compléter avec les observations réelles du test.*

1. **Résultat global** : le testeur a-t-il atteint l'objectif ? En combien de temps, avec combien d'aides ?
2. **Points de friction** : quelles étapes ont pris le plus de temps, et pourquoi ? *(On s'attend surtout aux configurations OAuth de Google et LinkedIn : projet Cloud, utilisateurs test, page entreprise LinkedIn, URL de redirection. Confirmer ou non avec les observations.)*
3. **Ce que la documentation a bien couvert** : quelles étapes se sont faites sans aucune question ?
4. **Dépendance à l'environnement** : différences entre sa machine et la nôtre (système, version de n8n, carte graphique et vitesse d'Ollama, port, comptes) et leurs effets.
5. **Sécurité** : comment les secrets ont-ils été gérés ? Le fait qu'aucun secret ne soit dans le JSON a-t-il compliqué ou simplifié le transfert ?
6. **Qualité du résultat** : avis du testeur sur les textes générés et sur l'utilité de la validation humaine.
7. **Corrections apportées** : liste des modifications faites dans le README, le registre ou le workflow après le test.
8. **Leçons retenues** : ce que ce test nous apprend sur la conception d'une automatisation transférable (documentation, nombre de services externes, choix des API, hébergement).
