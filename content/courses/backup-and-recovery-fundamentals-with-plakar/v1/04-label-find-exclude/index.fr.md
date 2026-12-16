---
aliases: ["/courses/protect-data-with-plakar/v1/04-label-find-exclude/"]
source_hash: "0695d2929fe9cd017e8c2f6ac02c27bd3ee29f79097f0e703b2b9a3cae2af0db"
title: "Étiqueter, retrouver, comparer, exclure"
layout: "lesson"
weight: 5
summary: "Donner aux instantanés des métadonnées interrogeables plus tard, retrouver des fichiers dans l'historique, comparer des instantanés et tenir les fichiers inutiles à l'écart."
duration_minutes: 40
lab: "container"
concepts: ["metadata", "selection", "exclusion"]
objectives: ["Associer des métadonnées aux instantanés et les interroger", "Retrouver des fichiers dans l'historique et comparer des instantanés", "Exclure des fichiers en toute sécurité et vérifier les règles"]
why: "Pendant un incident, trouver rapidement le bon instantané fait partie du temps de reprise. Les libellés comme la tâche et l'étiquette pilotent aussi la rétention plus tard. Les exclusions tiennent les caches et les fichiers temporaires à l'écart, mais une mauvaise règle supprime silencieusement des données de toutes les sauvegardes futures : les règles sont donc toujours vérifiées avant usage."
expected_outcome: "`ls -tag daily` affiche exactement les instantanés quotidiens, et une simulation avec votre fichier d'exclusion ne liste aucune entrée `tmp/` ni aucun fichier `.bin`."
check: [{"q": "Que sélectionne `-days 7 -per-day 1` ?", "options": ["Tout ce qui date des 7 derniers jours plus un par jour pour toujours", "Au plus un instantané par jour sur les 7 derniers jours", "Exactement sept instantanés", "Seulement l'instantané le plus récent"], "answer": 1, "explain": "Au sein d'une même unité de temps, la fenêtre et le plafond par tranche forment une seule règle."}, {"q": "Comment lister tous les instantanés sauf ceux étiquetés `daily` ?", "options": ["`ls -tag -daily`", "`ls -tag '!daily'`", "`ls -exclude daily`", "`ls -not daily`"], "answer": 1, "explain": "Un préfixe `!` inverse une étiquette. Mettez-la entre guillemets pour que votre shell n'y touche pas."}, {"q": "Pourquoi lancer `backup -dry-run` après avoir modifié les règles d'exclusion ?", "options": ["Cela accélère la sauvegarde suivante", "Une mauvaise règle supprime silencieusement des données de tous les instantanés futurs", "Plakar l'exige", "Cela vide le cache"], "answer": 1, "explain": "Rien ne vous avertit des données que vous avez exclues. La simulation est le seul endroit où vous les voyez."}]
troubleshoot: ["`locate` ne trouve rien : mettez le motif entre guillemets, sinon votre shell le développe d'abord.", "Une règle d'exclusion n'a aucun effet : les règles suivent la syntaxe gitignore ; les répertoires nécessitent une barre oblique finale."]
---

## Métadonnées des instantanés

`backup` accepte des libellés qui sont stockés dans l'instantané et utilisables partout comme filtres :

```sh
$ plakar at $S backup -tag lab,daily -name docs -job nightly ~/plakar-lab/data/docs
$ plakar at $S ls -tags
```

| Option | Usage type |
| --- | --- |
| `-tag a,b` | Étiquettes libres ; peuvent aussi être définies via `PLAKAR_TAGS` |
| `-name` | Ce qui a été sauvegardé (`docs`, `postgres-main`) |
| `-job` | La tâche planifiée qui l'a produit |
| `-category`, `-environment`, `-perimeter` | Classification : par exemple `db`, `prod`, `eu-west` |

## Options de requête

`ls`, `check`, `locate`, `mount`, `sync` et `prune` partagent les mêmes options de sélection (`plakar help query`) ; `rm` n'accepte que les filtres. Les sélecteurs choisissent, les filtres restreignent :

| Type | Options | Combinaison |
| --- | --- | --- |
| Règles de temps, une par unité | `-days n` = les n derniers jours ; `-per-day m` = au plus m par jour. Idem pour les minutes, heures, semaines, mois, années et jours de la semaine (`-mondays`, `-per-monday`…) | Au sein d'une unité, les deux s'appliquent ensemble : `-days 7 -per-day 1` = un par jour sur les 7 derniers jours. Les règles d'unités différentes sont réunies (union) |
| Filtres | `-tag`, `-name`, `-job`, `-category`, `-environment`, `-perimeter`, `-root`, `-since`, `-before`, `-latest` | Intersection |

Sans règle de temps, tous les instantanés sont sélectionnés, puis filtrés.

`-since` et `-before` acceptent des dates (`2026-12-01`) ou des durées lisibles (`7d`, `2h30m`, `"a month"`). Préfixez une étiquette par `!` pour l'exclure : `-tag '!daily'`.

## Retrouver et comparer

```sh
$ plakar at $S locate '*.go'                        # toutes les correspondances, dans tous les instantanés
$ plakar at $S locate -snapshot <id> 'note1*'
$ plakar at $S diff <id1> <id2>                     # répertoires racines
$ plakar at $S diff -highlight <id1>:$HOME/plakar-lab/data/docs/note1.md <id2>:$HOME/plakar-lab/data/docs/note1.md
```

Mettez les motifs de `locate` entre guillemets pour que votre shell ne les développe pas.

## Exclure des fichiers

Les exclusions suivent la syntaxe gitignore :

```sh
$ plakar at $S backup -ignore 'tmp/' -ignore '*.tmp' ~/plakar-lab/data
$ plakar at $S backup -ignore-file ~/plakar-lab/.plakarignore ~/plakar-lab/data
$ plakar at $S backup -dry-run -ignore-file ~/plakar-lab/.plakarignore ~/plakar-lab/data
```

`-dry-run` affiche ce qui serait inclus et n'écrit rien. Utilisez-le chaque fois que vous modifiez les règles d'exclusion.
