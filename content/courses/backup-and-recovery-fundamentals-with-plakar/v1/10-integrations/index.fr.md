---
aliases: ["/courses/protect-data-with-plakar/v1/10-integrations/"]
source_hash: "02ce92a1ee10862229cd0a69e005b468396b427723eff1cdc832d77137711cd8"
title: "Intégrations"
layout: "lesson"
weight: 11
summary: "Installez des connecteurs pour que Plakar puisse stocker vers, sauvegarder depuis et restaurer vers autre chose que le système de fichiers local."
duration_minutes: 40
lab: "vm"
concepts: ["connectors", "least-privilege"]
objectives: ["Installer des paquets d'intégration", "Utiliser un dépôt distant et une source distante", "Planifier la protection d'un système que vous exploitez"]
why: "La plupart des données ne vivent pas sur un ordinateur portable : elles se trouvent dans des buckets, des bases de données et des outils SaaS. Un plan de protection couvre ces sources et place une copie ailleurs. Les connecteurs détiennent des identifiants : chacun ne reçoit donc que les accès dont il a besoin."
expected_outcome: "Le paquet `sftp` est installé et un dépôt SFTP en boucle locale contient une copie synchronisée du dépôt du TP."
check: [{"q": "Quels sont les trois types de connecteurs qu'une intégration peut fournir ?", "options": ["Entrée, sortie, cache", "Stockage, connecteur d'importation, connecteur d'exportation", "Client, serveur, proxy", "Lecture, écriture, suppression"], "answer": 1, "explain": "Le stockage héberge un dépôt, un connecteur d'importation est une source de sauvegarde, un connecteur d'exportation une destination de restauration."}, {"q": "Quels connecteurs sont livrés avec Plakar v1.1.8 sans installer de paquet ?", "options": ["s3 et sftp", "fs, http, ptar, tar et stdio", "Seulement fs", "Tous"], "answer": 1, "explain": "Tout le reste, S3 et SFTP compris, s'installe avec `plakar pkg add`."}, {"q": "Comment tester les identifiants d'un nouveau dépôt avant la première vraie exécution ?", "options": ["Lancer une sauvegarde et voir", "`plakar store ping <name>`", "`plakar check`", "`plakar login`"], "answer": 1, "explain": "`ping` vérifie la connectivité et les identifiants sans rien écrire."}]
troubleshoot: ["`pkg add` vous demande de vous connecter : lancez `plakar login`, ou construisez le paquet localement avec `plakar pkg build ./<recipe>.yaml`.", "L'authentification SFTP échoue : assurez-vous d'abord que `ssh` vers le même hôte fonctionne avec votre clé."]
---

Chaque intégration fournit jusqu'à trois connecteurs : un **stockage** (où réside un dépôt Kloset), un **connecteur d'importation** (une source de sauvegarde) et un **connecteur d'exportation** (une destination de restauration). Une fois installés, ils s'utilisent avec les mêmes commandes `store`, `source` et `destination` qu'au module 7.

| Famille | Exemples |
| --- | --- |
| Stockage et cloud | s3, sftp, gcs, azblob, webdav, smb, nfs, dropbox, googledrive, onedrive, rclone |
| Infrastructure | proxmox, kubernetes, etcd, vmware, vault |
| Bases de données | postgres, mysql, mongodb, mssql, sqlite |
| Autres | imap, notion, ldap, vss |

Le catalogue complet et les options de chaque connecteur se trouvent sur plakar.io/docs → Integrations.

## Installer des paquets

Les paquets précompilés proviennent du serveur de paquets de Plakar, qui demande une connexion gratuite :

```sh
$ plakar login                  # OAuth GitHub dans le navigateur (par défaut)
$ plakar login -email you@example.com
$ plakar pkg add sftp           # dernière version ; sftp@<version> en fixe une
$ plakar pkg show               # paquets installés
$ plakar pkg add -u             # met à jour tous les paquets installés
$ plakar pkg rm sftp
```

Pas envie de vous connecter : `plakar pkg build ./<recipe>.yaml` récupère les sources indiquées dans la recette de l'intégration (voir `plakar-pkg-recipe.yaml(5)`) et construit le paquet dans le répertoire courant (il faut `git`, `make` et une chaîne de compilation Go). La signature des paquets est vérifiée et votre propre construction n'est pas signée : installez-la avec `plakar pkg add -allow-unsigned ./<file>.ptar`. N'utilisez `-allow-unsigned` que pour vos propres constructions.

## En utiliser un

```sh
$ plakar store add nas sftp://backup@nas.local/srv/plakar passphrase_cmd="pass show plakar/nas"
$ plakar at @nas create
$ plakar at @lab sync to @nas

$ plakar source add web sftp://deploy@web1/var/www
$ plakar at @lab backup -tag web @web
```

Utilisez `plakar source ping web` ou `plakar store ping nas` pour tester la connectivité et les identifiants avant la première vraie exécution.
