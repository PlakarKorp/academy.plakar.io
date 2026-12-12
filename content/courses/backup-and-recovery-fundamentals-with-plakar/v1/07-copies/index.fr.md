---
aliases: ["/courses/protect-data-with-plakar/v1/07-copies/"]
source_hash: "d6f14fb75efb10272deb8f575c5288281fe34881f2d09455e668a9798531423f"
title: "Plus d'une copie"
layout: "lesson"
weight: 7
summary: "Conservez des copies indépendantes dans des dépôts séparés, servez un dépôt sur le réseau, et regroupez un dépôt dans un seul fichier portable."
duration_minutes: 50
lab: "container"
concepts: ["3-2-1-rule", "failure-domains", "ransomware-resilience"]
objectives: ["Conserver des copies indépendantes dans des dépôts séparés", "Servir un dépôt sur le réseau en toute sécurité", "Regrouper un dépôt dans une archive portable"]
why: "Un dépôt, c'est un seul domaine de défaillance : un disque, un bucket, un jeu d'identifiants. Un rançongiciel s'attaque à toutes les sauvegardes qu'il peut atteindre. La règle 3-2-1 (trois copies, deux supports, une hors site) et des copies qu'un client ne peut pas supprimer sont ce qui résiste à une mauvaise journée."
expected_outcome: "Les deux dépôts listent les mêmes identifiants d'instantanés, et une note restaurée depuis l'archive portable est identique à l'originale."
check: [{"q": "Que signifie 3-2-1 ?", "options": ["3 sauvegardes par jour, 2 vérifications, 1 restauration", "3 copies, 2 types de supports, 1 hors site", "3 dépôts, 2 clés, 1 administrateur", "3 semaines, 2 mois, 1 an"], "answer": 1, "explain": "Trois copies des données, sur deux types de supports, dont une hors site."}, {"q": "Vous exécutez `sync to` deux fois sans nouvel instantané entre les deux. Que transfère la seconde exécution ?", "options": ["Tout, à nouveau", "Rien", "Uniquement les métadonnées", "L'instantané le plus récent"], "answer": 1, "explain": "La synchronisation copie ce qui manque à la cible. C'est ce qui permet de la planifier sans risque."}, {"q": "Pourquoi `plakar server` refuse-t-il les suppressions par défaut ?", "options": ["Les suppressions sont lentes", "Pour qu'un client compromis ne puisse pas effacer l'historique", "HTTP ne permet pas de supprimer", "Cela économise de l'espace disque"], "answer": 1, "explain": "Un serveur de sauvegarde qui obéit à n'importe quelle suppression n'est qu'à un identifiant volé d'être vidé."}]
troubleshoot: ["La synchronisation demande une phrase secrète : l'autre dépôt a besoin de son propre `passphrase_cmd`.", "Le dépôt HTTP refuse l'accès : vérifiez que `auth_token` correspond au `-token` du serveur.", "Jeton refusé en HTTP non chiffré : ajoutez `insecure=true` dans le TP uniquement ; ailleurs, utilisez HTTPS."]
---

Un dépôt, c'est un seul domaine de défaillance : un disque, un bucket, un identifiant. La règle habituelle est la règle 3-2-1 : trois copies, sur deux types de supports, dont une hors site. Plakar vous y amène avec `sync`, qui copie des instantanés d'un dépôt à l'autre ; chaque dépôt garde sa propre clé de chiffrement.

## Synchroniser

```sh
$ plakar at @lab sync to @lab2              # envoie tout ce qui manque dans lab2
$ plakar at @lab sync <id> to @lab2         # un seul instantané
$ plakar at @lab sync -since 7d with @lab2  # dans les deux sens, dernière semaine seulement
$ plakar at @lab2 sync from @lab            # récupère, lancé depuis l'autre côté
```

`sync` accepte les options de requête du module 4, et ne transfère que les fragments absents de la cible.

## Servir un dépôt en HTTP

`plakar server` expose un dépôt ; les clients l'utilisent comme un dépôt `http://` ou `https://`.

```sh
# sur l'hôte de sauvegarde
$ plakar at @lab2 server -listen 127.0.0.1:9876 -token s3cret

# sur le client
$ plakar store add remote http://127.0.0.1:9876 auth_token=s3cret insecure=true \
    passphrase_cmd="cat $HOME/.config/plakar/lab2.key"
$ plakar at @remote ls
```

Le serveur ne fait transiter que des données chiffrées ; la phrase secrète reste sur le client. Les suppressions sont refusées sauf si le serveur est lancé avec `-allow-delete`. En dehors de localhost, utilisez `-cert` et `-key` pour HTTPS ; `insecure=true` sert uniquement à envoyer un jeton en HTTP non chiffré dans un TP.

## Stockage distant

La v1.1.8 est livrée avec les connecteurs `fs`, `http`, `ptar`, `tar` et `stdio`. S3, SFTP et les autres sont des paquets à installer (module 10), qui s'utilisent ensuite de la même façon :

```sh
$ plakar store add offsite s3://s3.eu-west-3.amazonaws.com/my-backups \
    access_key=… secret_access_key=… passphrase_cmd="pass show plakar/offsite"
$ plakar at @offsite create
$ plakar at @lab sync to @offsite
```

## Archives portables : ptar

Un fichier `.ptar` est un dépôt Kloset complet et chiffré, en un seul fichier. Idéal pour l'archivage à froid, les supports amovibles, ou pour remettre une sauvegarde à quelqu'un.

```sh
$ plakar ptar -o ~/plakar-lab/lab.ptar -k @lab               # regroupe un dépôt existant
$ plakar ptar -o ~/plakar-lab/docs.ptar ~/plakar-lab/data/docs # sauvegarde des chemins directement dans un ptar
$ plakar at ptar://$HOME/plakar-lab/lab.ptar ls
```
