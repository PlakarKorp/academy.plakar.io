---
aliases: ["/courses/protect-data-with-plakar/v1/01-first-store/"]
source_hash: "d2f29ff7676a345e03f54f417738362f89089ba8ff7be68b056b0f48c7e17a84"
title: "Installer Plakar et créer un dépôt"
layout: "lesson"
weight: 2
summary: "Un binaire `plakar` fonctionnel et un dépôt Kloset chiffré et vide dans le TP."
duration_minutes: 40
lab: "container"
concepts: ["repository", "encryption-at-rest", "deduplication"]
objectives: ["Installer Plakar sur votre système", "Créer un dépôt Kloset chiffré", "Expliquer pourquoi un dépôt de sauvegarde est chiffré par défaut"]
why: "Une sauvegarde n'est sûre que si l'endroit où elle est conservée l'est aussi. Les sauvegardes finissent généralement sur un stockage auquel vous faites moins confiance qu'à l'original : un bucket cloud, un NAS, un disque externe. Chiffrer le dépôt garantit qu'un disque volé ou un bucket qui fuit ne révèle rien. Plakar chiffre par défaut : le choix sûr est aussi le plus simple."
expected_outcome: "`plakar version` affiche v1.1.8 ou plus récent, et `plakar at $S ls` s'exécute sans erreur et ne liste aucun instantané."
check: [{"q": "Vous perdez la phrase secrète d'un dépôt chiffré. Que pouvez-vous récupérer ?", "options": ["Tout, avec `plakar create -reset`", "Rien : les données ne peuvent pas être déchiffrées", "Seulement les noms de fichiers", "Tout, en le demandant à l'équipe Plakar"], "answer": 1, "explain": "Plakar ne conserve aucune copie de votre clé. Sans la phrase secrète, les données ne peuvent pas être déchiffrées, ni par vous ni par personne d'autre."}, {"q": "Sans `at`, quel dépôt une commande `plakar` utilise-t-elle ?", "options": ["Le répertoire courant", "`~/.plakar`", "`/var/backups`", "Aucun : elle échoue"], "answer": 1, "explain": "`~/.plakar` est le dépôt par défaut. Ce cours passe toujours `at` pour que vous n'y touchiez jamais par accident."}, {"q": "Pourquoi deux fichiers aux noms différents peuvent-ils partager le même espace dans un dépôt ?", "options": ["Plakar compresse les noms", "Les fragments sont adressés par l'empreinte de leur contenu", "Plakar ne garde que le fichier le plus récent", "Ils ne le peuvent pas"], "answer": 1, "explain": "Les fragments sont nommés d'après leur contenu. Un contenu identique donne des fragments identiques, quel que soit le nom du fichier."}]
troubleshoot: ["`plakar: command not found` : le binaire n'est pas dans votre `PATH`. Ouvrez un nouveau shell, ou vérifiez avec `which plakar`.", "Code de sortie 77 sur `ls` : phrase secrète erronée, ou `PLAKAR_PASSPHRASE` n'est pas exportée dans ce shell.", "macOS refuse d'exécuter le binaire : autorisez-le dans Réglages Système, Confidentialité et sécurité."]
---

## Concepts

| Terme | Ce que c'est |
| --- | --- |
| Dépôt Kloset | Le dépôt qui contient vos sauvegardes. Un répertoire, un bucket, un chemin SFTP, un fichier `.ptar`… Chiffré par défaut. |
| Instantané | Une exécution de sauvegarde, immuable. Identifié par un ID ; porte des métadonnées (étiquettes, nom, tâche…). |
| Fragment | Les données sont découpées en fragments définis par le contenu, adressés par leur empreinte. Un fragment déjà présent dans le dépôt n'est jamais écrit deux fois : c'est la déduplication. |
| Source (connecteur d'importation) | D'où viennent les données : le système de fichiers local par défaut, ou S3, SFTP, une base de données… grâce aux intégrations. |
| Destination (connecteur d'exportation) | Où une restauration écrit : un répertoire local par défaut, ou une cible distante. |

Chaque commande prend la forme `plakar [at <store>] <subcommand> …`. Sans `at`, Plakar utilise `~/.plakar`. Dans ce cours, nous passons toujours `at $S`.

## Installation

| Plateforme | Commande |
| --- | --- |
| macOS | `brew install plakarkorp/tap/plakar` (puis autorisez le binaire dans Réglages Système → Confidentialité et sécurité) |
| Debian / Ubuntu | Ajoutez le dépôt APT, puis `sudo apt-get install plakar` (étapes complètes ci-dessous) |
| Fedora / RPM | Ajoutez `/etc/yum.repos.d/plakar.repo`, puis `sudo dnf install plakar` |
| Arch | `yay -S plakar` |
| Toute plateforme, avec Go ≥ 1.26.10 | `go install github.com/PlakarKorp/plakar@v1.1.8` |
| Windows / autres | Binaire depuis plakar.io/download, placé dans votre `PATH` |

Debian / Ubuntu en détail :

```sh
$ sudo apt-get install -y curl gnupg2
$ curl -fsSL https://plakar.io/dist/keys/plakar-packages.gpg | sudo gpg --dearmor -o /usr/share/keyrings/plakar.gpg
$ echo "deb [signed-by=/usr/share/keyrings/plakar.gpg] https://plakar.io/dist/repos/deb/ stable main" | sudo tee /etc/apt/sources.list.d/plakar.list
$ sudo apt-get update && sudo apt-get install plakar
```

Vérifiez :

```sh
$ plakar version
```

## Préparer le TP

Tout se passe dans un répertoire de TP jetable, pour ne jamais toucher à `~/.plakar` ni à de vraies données :

```sh
$ mkdir -p ~/plakar-lab && cd ~/plakar-lab
$ export S=~/plakar-lab/store          # le dépôt Kloset que nous allons créer
$ export PLAKAR_PASSPHRASE='lab-only-passphrase'   # pour le TP uniquement ; le module 7 remplace ceci
```

Créez un petit jeu de données avec du texte, des binaires et une arborescence imbriquée :

```sh
$ mkdir -p data/docs data/src data/media data/tmp
$ for i in $(seq 1 20); do echo "note $i: $(date)" > data/docs/note$i.md; done
$ printf 'package main\n\nfunc main() {}\n' > data/src/main.go
$ head -c $((20*1024*1024)) /dev/urandom > data/media/blob.bin
$ echo scratch > data/tmp/cache.tmp
```

Pour réinitialiser le TP à tout moment : `rm -rf ~/plakar-lab`, puis relancez la préparation.

## Créer un dépôt

```sh
$ plakar at $S create
```

Comme `PLAKAR_PASSPHRASE` est définie, Plakar ne pose pas de question. Sans elle, `create` demande la phrase secrète deux fois. Perdez la phrase secrète et les données sont perdues : il n'existe aucune récupération.

Un dépôt non chiffré nécessite `create -plaintext`, et toute commande ultérieure sur ce dépôt refuse de s'exécuter si `PLAKAR_INSECURE_PLAINTEXT` n'est pas définie. Évitez-le en dehors des tests.
