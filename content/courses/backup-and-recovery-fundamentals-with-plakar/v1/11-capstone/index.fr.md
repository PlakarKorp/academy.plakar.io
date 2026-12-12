---
aliases: ["/courses/protect-data-with-plakar/v1/11-capstone/"]
source_hash: "2d74bf6e7a9837ddcec384ae9755cdfd95f8085f3f073bb8fac9f026dd5d00ec"
title: "Projet final : sauvegarder une vraie machine"
layout: "lesson"
weight: 11
summary: "Concevez une installation à laquelle vous confieriez une vraie machine, puis prouvez-la en récupérant après une perte simulée."
duration_minutes: 120
lab: "vm"
concepts: ["backup-architecture", "disaster-recovery"]
objectives: ["Concevoir et faire tourner une installation de sauvegarde complète", "Récupérer après une perte simulée", "Mesurer le temps de reprise et le documenter"]
why: "Chaque leçon a couvert une pièce. Une installation réelle a besoin de toutes à la fois, et seul un exercice de restauration montre si elles s'emboîtent. Le chiffre avec lequel vous repartez, la durée d'une reprise complète, est un chiffre que la plupart des organisations ne connaissent pas."
expected_outcome: "Une procédure d'exploitation (runbook) d'une page et un temps de reprise mesuré à partir de la seule copie hors site."
check: []
troubleshoot: []
---

Construisez une installation de sauvegarde à laquelle vous confieriez votre propre ordinateur portable ou un petit serveur, puis prouvez qu'elle fonctionne en récupérant après une perte simulée. Prévoyez 1 à 2 heures.

## Exigences

- [ ] Deux dépôts dans des domaines de défaillance différents : l'un local ou sur un NAS, l'autre hors site (S3, SFTP vers un autre hôte, ou un `.ptar` sur un support amovible que vous faites tourner).
- [ ] Chaque dépôt a sa propre phrase secrète, fournie par `passphrase_cmd` depuis un gestionnaire de secrets. Rien de secret dans l'historique du shell ni dans les fichiers d'unité.
- [ ] Au moins deux sources nommées avec leur propre `-job` et leurs propres étiquettes, par exemple `home` et `etc`, avec un fichier d'exclusion testé.
- [ ] Une tâche nocturne : `backup -check` de chaque source, puis `sync to` vers le dépôt hors site.
- [ ] Une tâche hebdomadaire : `check` complet des deux dépôts, `prune -policy` sur chacun avec sa propre politique, puis `maintenance`.
- [ ] Le dépôt hors site conserve plus d'historique que le local ; les deux politiques sont vérifiées à blanc avant le premier `-apply`.
- [ ] Les échecs sont visibles : le planificateur signale une unité en échec, et vous savez où se trouvent les journaux.

## Exercice de restauration

1. Choisissez un répertoire que vous sauvegardez et enregistrez une somme de contrôle de son arborescence : `find <dir> -type f -exec sha256sum {} + | sort > /tmp/before.txt`.
2. Faites comme si le dépôt principal était perdu : renommez son répertoire, ou faites-le pointer avec `plakar store set` vers un emplacement bidon.
3. Depuis le seul dépôt hors site, restaurez le répertoire dans un emplacement temporaire.
4. Recalculez les sommes de contrôle sur l'arborescence restaurée et comparez-les avec `/tmp/before.txt`.
5. Reconstruisez le dépôt principal : créez un nouveau dépôt, faites un `sync from` depuis le dépôt hors site, un `check` complet, puis refaites pointer le nom du dépôt vers lui.
6. Chronométrez chaque étape. Le temps de reprise est un chiffre que vous devriez connaître avant d'en avoir besoin.

## Livrable

Une procédure d'exploitation (runbook) d'une page : noms et emplacements des dépôts, où se trouve chaque phrase secrète, planification, politiques, comment restaurer un fichier, comment tout restaurer, et le temps de reprise mesuré.
