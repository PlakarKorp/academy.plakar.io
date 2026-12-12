---
aliases: ["/courses/protect-data-with-plakar/v1/reference/"]
source_hash: "ed4f8b5c6e7da0f47aa169364d4b5ea8317e0270ecf6fb79d570e30e0c48e4d3"
title: "Aide-mémoire"
layout: "lesson"
weight: 99
kind: "reference"
summary: "Commandes, codes de sortie et variables d'environnement sur une seule page."
---

| Tâche | Commande |
| --- | --- |
| Créer un dépôt | `plakar at <store> create` |
| Sauvegarder | `plakar at @s backup [-check] [-tag t] [-ignore-file f] <path or @source>` |
| Lister les instantanés / le contenu | `plakar at @s ls` · `plakar at @s ls -recursive <id>:/path` |
| Détails d'un instantané et erreurs de lecture | `plakar at @s info <id>` · `info -errors <id>` |
| Restaurer | `plakar at @s restore -to <dir or @dest> <id>[:/path]` |
| Afficher un fichier | `plakar at @s cat <id>:/path` |
| Exporter en tar.gz / zip | `plakar at @s archive -format tarball\|zip -output f <id>:/path` |
| Parcourir | `plakar at @s ui` · `plakar at @s mount -to ~/mnt` |
| Rechercher / comparer | `plakar at @s locate 'pattern'` · `plakar at @s diff <id1> <id2>` |
| Vérifier | `plakar at @s check` · `check -fast -latest` |
| Copier vers un autre dépôt | `plakar at @s sync to @other` |
| Supprimer | `plakar at @s rm -apply <id>` |
| Appliquer la rétention | `plakar at @s prune -policy p -apply` |
| Récupérer de l'espace | `plakar at @s maintenance` |
| Configurations nommées | `plakar store\|source\|destination add\|set\|show\|ping\|rm …` |
| Politiques | `plakar policy add\|set\|show\|rm …` |
| Intégrations | `plakar login` · `plakar pkg add\|show\|rm <name>` |
| Archive en un seul fichier | `plakar ptar -o f.ptar -k @s` · `plakar at ptar://f.ptar ls` |
| Servir un dépôt | `plakar at @s server -listen host:port -token t` |
| Aide | `plakar help` · `plakar help <command>` · `plakar help query` |

## Codes de sortie

| Code | Signification |
| --- | --- |
| 0 | Succès |
| 1 | Erreur générale |
| 64 | Arguments ou options invalides |
| 65 | Échec de la vérification d'intégrité des données |
| 66 | Dépôt impossible à ouvrir ou introuvable |
| 77 | Phrase secrète incorrecte, fichier de clé manquant, ou dépôt en clair sans `PLAKAR_INSECURE_PLAINTEXT` |
| 78 | Version de dépôt incompatible |

## Environnement et fichiers

| Nom | Rôle |
| --- | --- |
| `PLAKAR_PASSPHRASE` | Phrase secrète du dépôt (remplacée par `-keyfile` et par la configuration du dépôt) |
| `PLAKAR_REPOSITORY` | Dépôt par défaut au lieu de `~/.plakar` |
| `PLAKAR_TAGS` | Étiquettes par défaut pour `backup` |
| `PLAKAR_INSECURE_PLAINTEXT` | Active explicitement les dépôts non chiffrés |
| `~/.config/plakar/{stores,sources,destinations}.yml` | Configurations nommées |
| `~/.cache/plakar` | Cache local ; peut être supprimé sans risque, reconstruit à la demande |
