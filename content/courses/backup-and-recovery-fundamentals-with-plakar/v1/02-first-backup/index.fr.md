---
aliases: ["/courses/protect-data-with-plakar/v1/02-first-backup/"]
source_hash: "34f673f8dc6ffc1d25fafd9383a4272bfd8d474fc447b07033c3e866c2e0a506"
title: "Votre première sauvegarde"
layout: "lesson"
weight: 2
summary: "Prendre des instantanés, les lister, les parcourir et voir la déduplication à l'œuvre."
duration_minutes: 30
lab: "container"
concepts: ["snapshot", "recovery-point-objective", "content-defined-chunking"]
objectives: ["Prendre, lister et inspecter des instantanés", "Mesurer la déduplication sur des sauvegardes répétées", "Trouver les fichiers qu'une sauvegarde n'a pas pu lire"]
why: "Un instantané est un point dans le temps auquel vous pouvez revenir. La fréquence à laquelle vous en prenez détermine la quantité de travail que vous pouvez perdre : l'objectif de point de reprise (RPO). La déduplication rend les instantanés fréquents abordables, car les données inchangées ne sont jamais stockées deux fois."
expected_outcome: "`plakar at $S ls` liste au moins trois instantanés, et le dépôt a grossi bien moins que trois fois la taille du jeu de données."
check: [{"q": "Vous sauvegardez une seconde fois un répertoire inchangé. Qu'est-ce que le dépôt y gagne ?", "options": ["Une seconde copie complète", "Presque rien : seulement les métadonnées de l'instantané", "La moitié d'une copie", "Rien du tout, la sauvegarde est refusée"], "answer": 1, "explain": "Chaque fragment est déjà dans le dépôt : seules les métadonnées décrivant le nouvel instantané sont écrites."}, {"q": "Où trouvez-vous les fichiers qui n'ont pas pu être lus pendant une sauvegarde ?", "options": ["`plakar check`", "`plakar info -errors <id>`", "`plakar ls -recursive`", "Nulle part, la sauvegarde échoue"], "answer": 1, "explain": "La sauvegarde va jusqu'au bout et enregistre ce qu'elle a ignoré. `info -errors` liste ces fichiers."}, {"q": "Un octet est inséré au début d'un fichier de 20 Mo. Que stocke la sauvegarde suivante ?", "options": ["Le fichier entier à nouveau", "Seulement les fragments autour de la modification", "Rien", "Un fichier de différences"], "answer": 1, "explain": "Les limites des fragments suivent le contenu : elles se réalignent après l'insertion. Des blocs de taille fixe seraient tous décalés."}]
troubleshoot: ["`ls <id>:path` n'affiche rien : les chemins dans un instantané sont absolus. Utilisez `$HOME/...`, et non `~/...` entre les guillemets.", "Erreurs de permissions pendant la sauvegarde : examinez-les avec `info -errors`, et lancez la sauvegarde avec un utilisateur qui peut lire les fichiers."]
---

## Prendre un instantané

```sh
$ plakar at $S backup ~/plakar-lab/data
```

Sans chemin, `backup` prend un instantané du répertoire courant. Ajoutez `-check` pour vérifier l'instantané juste après son écriture ; cela vaut la peine sur toute tâche planifiée.

## Lister les instantanés et leur contenu

```sh
$ plakar at $S ls                                   # tous les instantanés, ID courts
$ plakar at $S ls -uuid                             # ID complets
$ plakar at $S ls <id>                              # racine d'un instantané
$ plakar at $S ls -recursive <id>:$HOME/plakar-lab/data/docs
```

Les chemins à l'intérieur d'un instantané sont les chemins absolus qui ont été sauvegardés : `<id>:/path` commence donc toujours par `/`.

## Inspecter

```sh
$ plakar at $S info          # le dépôt : configuration, chiffrement, tailles
$ plakar at $S info <id>     # un instantané : métadonnées, taille, décomptes
$ plakar at $S info -errors <id>   # fichiers qui n'ont pas pu être lus pendant la sauvegarde
```

Une sauvegarde qui a rencontré des fichiers illisibles va quand même jusqu'au bout. `info -errors` vous permet de savoir ce qui a été ignoré.
