---
aliases: ["/courses/protect-data-with-plakar/v1/03-restore/"]
source_hash: "cb0bc107aecfec55259cb4c3908e714d5606b8a2e7522049b1ae040d771a446d"
title: "Récupérer ses données"
layout: "lesson"
weight: 3
summary: "Restaurer un instantané entier, un seul fichier, ou simplement lire un fichier, sans toucher aux données en service. Une sauvegarde que vous n'avez jamais restaurée n'est qu'une hypothèse."
duration_minutes: 40
lab: "container"
concepts: ["recovery-time-objective", "restore-drill"]
objectives: ["Restaurer un instantané, un répertoire ou un seul fichier", "Exporter des données sous forme d'archive", "Prouver qu'une restauration est identique à l'original"]
why: "Personne n'a besoin de sauvegardes ; tout le monde a besoin de restaurations. Le temps que prend une restauration est l'objectif de temps de reprise (RTO), et une sauvegarde qui n'a jamais été restaurée n'est qu'une hypothèse. Des exercices de restauration réguliers permettent aux équipes de découvrir à l'avance qu'il manque quelque chose."
expected_outcome: "Une note supprimée est restaurée à l'octet près, et une restauration complète dans `/tmp/drill` correspond à l'arborescence en service selon `diff -r`."
check: [{"q": "Pourquoi toujours passer `-to` à `restore` ?", "options": ["C'est plus rapide", "Sans cette option, les fichiers sont écrits dans le répertoire courant", "Elle chiffre la sortie", "La commande l'exige"], "answer": 1, "explain": "Sans `-to`, `restore` écrit là où vous vous trouvez, ce qui peut écraser les données mêmes que vous protégez."}, {"q": "Un collègue a besoin de quelques fichiers en une seule pièce jointe. Quelle commande ?", "options": ["`plakar restore`", "`plakar archive -format zip`", "`plakar cat`", "`plakar sync`"], "answer": 1, "explain": "`archive` produit une archive tar ou zip de n'importe quel chemin d'un instantané."}, {"q": "Quand un exercice de restauration a-t-il réussi ?", "options": ["Quand `restore` se termine avec 0", "Quand des fichiers apparaissent dans la cible", "Quand l'arborescence restaurée est identique à la source, par exemple quand `diff -r` n'affiche rien", "Quand le dépôt est plus petit"], "answer": 2, "explain": "Seule une comparaison prouve que le contenu est correct. Un code de sortie indique seulement que la commande s'est exécutée."}]
troubleshoot: ["La restauration échoue sur la propriété des fichiers avec un utilisateur non root : ajoutez `-skip-permissions`.", "`mount` échoue : installez FUSE (`fuse3` sous Linux, macFUSE sous macOS), ou parcourez avec `plakar ui` à la place.", "`ui` sur une machine distante : lancez-le avec `-addr localhost:9090 -no-spawn` et ouvrez un tunnel SSH vers ce port."]
---

## Cinq façons de récupérer

| Besoin | Commande |
| --- | --- |
| Instantané entier vers un répertoire | `plakar at $S restore -to /tmp/r <id>` |
| Un fichier ou une sous-arborescence | `plakar at $S restore -to /tmp/r <id>:$HOME/plakar-lab/data/docs` |
| Afficher un fichier | `plakar at $S cat <id>:$HOME/plakar-lab/data/docs/note1.md` |
| Un tar / tar.gz / zip à transmettre à quelqu'un | `plakar at $S archive -format tarball -output docs.tar.gz <id>:$HOME/plakar-lab/data/docs` |
| Parcourir en lecture seule | `plakar at $S mount -to ~/mnt` (FUSE) ou `plakar at $S ui` (web) |

Passez toujours `-to`. Sans cette option, `restore` écrit dans le répertoire courant, et sans ID d'instantané, il restaure le répertoire courant depuis le dernier instantané correspondant. Les deux se déclenchent facilement par accident depuis l'intérieur des données que vous vouliez protéger.

Compléments utiles :

- `restore -skip-permissions` restaure avec les modes par défaut (0750 pour les répertoires, 0640 pour les fichiers) quand la propriété échouerait, par exemple avec un utilisateur non root.
- `cat -highlight` ajoute la coloration syntaxique ; `cat -decompress` décompresse les fichiers `.gz` à la volée.
- `archive -rebase` retire le chemin de tête pour que l'archive commence au répertoire sélectionné.
- `ui` ouvre l'interface web dans votre navigateur, sur localhost, avec un jeton d'accès. Utilisez `-addr localhost:9090 -no-spawn` sur une machine sans écran et faites passer le port par un tunnel SSH. N'utilisez pas `-no-auth` ni `-cors` sur quoi que ce soit d'accessible depuis un réseau.
- `mount` nécessite FUSE (`fuse3` sous Linux, macFUSE sous macOS). Démontez avec `umount ~/mnt` (`fusermount -u` sur certaines installations Linux).
