# ContentFlow AI — Environnement technique

## Machine de développement

| Élément | Version utilisée |
|---|---|
| Système d'exploitation | Windows 11 Famille 64 bits (build 26200) |
| Docker Desktop | 29.3.1, pour héberger n8n |
| n8n | Image officielle `n8nio/n8n`, version **2.48.6** (version utilisée pour le test d'import et d'exécution) |
| Ollama | 0.21.2, modèle `qwen2.5:7b` (4,7 Go) |
| Carte graphique | NVIDIA GeForce RTX 4050 Laptop, 6 Go de mémoire vidéo |
| Node.js | 24.15.0 (seulement pour enregistrer la vidéo de démo ; inutile pour l'automatisation) |
| Python | 3.11.9 (démo Python) |
| Navigateur | Google Chrome (interface n8n, démo web) |

## Configuration minimale pour la nouvelle machine

| Besoin | Minimum |
|---|---|
| Système | Windows 10/11, macOS 12+ ou Linux 64 bits |
| Mémoire | 16 Go de RAM conseillés (n8n + Ollama + démo Python) |
| Carte graphique | Conseillée : 6 Go de mémoire vidéo pour `qwen2.5:7b` (environ 30 s pour 3 versions). Sans GPU, cela fonctionne sur processeur, mais en plusieurs minutes ; `qwen2.5:3b` est alors plus adapté |
| Disque | Environ 8 Go (image n8n, modèle Ollama 4,7 Go, dépendances Python et modèle d'embeddings ≈ 1,5 Go) |
| Réseau | Accès Internet sortant vers Google, Slack et LinkedIn (le modèle de langage tourne en local) |
| Logiciels | Ollama, et Docker Desktop **ou** Node.js 20+ (pour `npx n8n`) |
| Comptes | Google, espace de travail Slack, LinkedIn (voir le registre des credentials). Aucun compte payant |

## Hébergement de n8n : 3 options

| Option | Commande / démarche | Remarque |
|---|---|---|
| **Docker (recommandé)** | `docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n` | Les données (workflows, credentials chiffrés) sont gardées dans le volume `n8n_data` |
| npx | `npx n8n` | Nécessite Node.js 20+ ; données dans `~/.n8n` |
| n8n Cloud | Créer un compte sur n8n.io | Déconseillé ici : n8n Cloud ne peut pas joindre l'Ollama installé sur votre ordinateur |

## Variables d'environnement de n8n (facultatives)

| Variable | Valeur d'exemple | Rôle |
|---|---|---|
| `GENERIC_TIMEZONE` | `Africa/Casablanca` | Fuseau horaire des exécutions |
| `WEBHOOK_URL` | `https://mon-n8n.exemple.com/` | Adresse publique de n8n, nécessaire si la personne qui valide dans Slack n'est pas sur la machine qui héberge n8n |
| `N8N_ENCRYPTION_KEY` | chaîne aléatoire | Clé de chiffrement des credentials. À fixer si on veut déplacer le volume de données vers une autre machine |

Avec Docker, on les passe avec `-e`, par exemple `-e GENERIC_TIMEZONE=Africa/Casablanca`.

## Ports utilisés

| Port | Service |
|---|---|
| 5678 | Interface et webhooks n8n |
| 8765 | Démo Python (FastAPI) |
| 11434 | Ollama (modèle de langage local) |

## Vérification effectuée

Le 8 décembre 2026, dans un n8n 2.48.6 isolé (Docker, port 5679) :

- import de `contentflow_workflow.json` en ligne de commande : réussi ;
- exécution de la partie IA (idée de test → contexte brand voice → 3 agents Ollama → assemblage du message) : les 15 nœuds de cette partie s'exécutent sans erreur, en environ 35 secondes.

Les nœuds Google Sheets, Slack et LinkedIn n'ont pas été exécutés, faute de comptes connectés : ils seront vérifiés pendant le test de transférabilité.
