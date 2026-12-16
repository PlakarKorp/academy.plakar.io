---
source_hash: "3d7bb3bfa1c76b6c3317980ce7e6a32c2d25ac560367158b2f34bfe9558f5f6d"
title: "Les bases de la sauvegarde"
layout: "lesson"
weight: 1
summary: "Ce qu'est une sauvegarde, ce contre quoi elle protège, et les quelques règles que suit tout plan de sauvegarde, avant de toucher au moindre outil."
duration_minutes: 40
lab: "none"
concepts: ["backup", "recovery-point-objective", "recovery-time-objective", "3-2-1-rule", "failure-domains"]
objectives: ["Nommer les incidents auxquels une sauvegarde doit survivre", "Distinguer une sauvegarde d'une copie, d'une synchronisation, du RAID et d'un instantané de système de fichiers", "Fixer un objectif de point de reprise (RPO) et un objectif de temps de reprise (RTO) pour un jeu de données", "Appliquer la règle 3-2-1 et expliquer pourquoi seule une restauration fait foi"]
why: "Les outils changent ; les questions restent. Qu'est-ce qui peut mal tourner, combien pouvez-vous vous permettre de perdre, en combien de temps devez-vous repartir, et comment savoir que cela fonctionnera ? Répondez d'abord à ces questions, et n'importe quel outil de sauvegarde, Plakar compris, devient le moyen d'exécuter un plan plutôt qu'un plan en soi."
expected_outcome: "Pour un jeu de données qui compte pour vous, vous savez dire à quoi il doit survivre, quels sont son RPO et son RTO, et où se trouveraient ses trois copies."
check: [{"q": "Un fichier est supprimé par erreur sur un portable synchronisé avec un espace de stockage en ligne. Qu'advient-il de la copie en ligne ?", "options": ["Elle garde le fichier pour toujours", "Elle est supprimée aussi, à la synchronisation suivante", "Elle passe automatiquement dans une sauvegarde", "La synchronisation refuse de supprimer des fichiers"], "answer": 1, "explain": "Une synchronisation reproduit l'état actuel, erreurs comprises. Certains services gardent une corbeille pendant quelque temps, mais ce n'est pas une sauvegarde versionnée et indépendante."}, {"q": "Vos sauvegardes tournent chaque nuit à 1 h. Un disque tombe en panne à 18 h. Combien pouvez-vous perdre au maximum ?", "options": ["Rien", "Environ 17 heures de travail", "Une semaine", "Seulement les fichiers ouverts à 18 h"], "answer": 1, "explain": "Tout ce qui a changé depuis la dernière sauvegarde est perdu. La fréquence des sauvegardes fixe l'objectif de point de reprise (RPO)."}, {"q": "Le RAID 1 met deux disques en miroir. Contre quoi protège-t-il ?", "options": ["Une suppression accidentelle", "Un rançongiciel", "La panne d'un disque", "Un incendie dans la salle serveur"], "answer": 2, "explain": "Le RAID permet à une machine de continuer à tourner quand un disque tombe en panne. Une suppression, ou un chiffrement par un rançongiciel, est répercutée sur les deux disques à la fois."}, {"q": "Quand savez-vous qu'une sauvegarde fonctionne ?", "options": ["Quand la tâche de sauvegarde signale un succès", "Quand le dépôt grossit", "Quand vous avez restauré à partir d'elle et comparé le résultat", "Quand elle est chiffrée"], "answer": 2, "explain": "Seule une restauration prouve que les données peuvent revenir. Une sauvegarde réussie prouve seulement que quelque chose a été écrit."}]
troubleshoot: ["`rsync: command not found` : installez-le avec votre gestionnaire de paquets, ou sautez la démonstration ; le reste du module ne demande aucun logiciel.", "Vous ne savez pas quelles données comptent le plus ? Demandez-vous ce qui ferait le plus mal si cela disparaissait ce soir, et ce qui serait le plus long à reconstruire."]
---

Ce module n'utilise aucun outil de sauvegarde. Il pose ce que toute sauvegarde doit accomplir, pour que chaque module suivant réponde à une question que vous vous posez déjà.

## Ce qui tourne mal

Les données se perdent rarement de façon spectaculaire. Les causes habituelles, à peu près de la plus fréquente à la moins fréquente :

| Incident | Exemple |
| --- | --- |
| Erreur humaine | Un fichier supprimé ou écrasé, le mauvais répertoire nettoyé |
| Panne matérielle | Un disque meurt, un portable ne démarre plus |
| Défaut logiciel | Un bogue ou un plantage corrompt un fichier ou une base de données |
| Vol ou perte | Un portable oublié dans un train, un téléphone volé |
| Acte malveillant | Un rançongiciel chiffre tous les fichiers qu'il peut atteindre ; un intrus supprime des données |
| Sinistre sur site | Un incendie, une inondation ou une surtension détruit toutes les machines d'un même lieu |

Certains incidents se remarquent tout de suite. D'autres, comme une corruption silencieuse ou une intrusion, se découvrent des semaines plus tard. Un plan doit couvrir les deux.

## Des copies qui ne sont pas des sauvegardes

Plusieurs mécanismes courants ressemblent à une protection, mais chacun ne couvre qu'une partie du tableau ci-dessus.

| Mécanisme | Protège contre | Ne protège pas contre |
| --- | --- | --- |
| Une copie manuelle sur le même disque | Un fichier écrasé par erreur | La panne du disque, le vol, un rançongiciel |
| Synchronisation (espace de stockage en ligne, miroir) | La perte d'un appareil | La suppression et le chiffrement : ils sont synchronisés aussi |
| RAID | La panne d'un disque | La suppression, la corruption, un rançongiciel, un sinistre |
| Instantané de système de fichiers | Les erreurs récentes, vite annulées | La perte du disque ou de la machine qui les contient |

Une **sauvegarde** est une copie :

- **séparée** de l'original, pour qu'un même incident ne puisse pas détruire les deux ;
- **versionnée**, pour pouvoir revenir à avant l'erreur, la corruption ou l'attaque ;
- **restaurable**, dans un délai connu, par quelqu'un qui sait comment faire.

## Une démonstration : une synchronisation n'est pas une sauvegarde

Essayez ceci dans un répertoire jetable. Il ne faut qu'un shell et `rsync`.

```sh
$ mkdir -p /tmp/sync-demo/src && cd /tmp/sync-demo
$ echo "important" > src/report.txt
$ rsync -a --delete src/ mirror/      # « sauvegarder » en faisant un miroir
$ rm src/report.txt                   # une erreur
$ rsync -a --delete src/ mirror/      # l'exécution planifiée suivante
$ ls mirror/
```

Le miroir est vide : l'erreur a été fidèlement copiée. Une sauvegarde versionnée contiendrait encore le `report.txt` de la veille. Faites le ménage avec `rm -rf /tmp/sync-demo`.

## Combien pouvez-vous perdre, en combien de temps devez-vous repartir

Deux chiffres transforment « il nous faut des sauvegardes » en plan.

| Objectif | Question | Fixé par |
| --- | --- | --- |
| Objectif de point de reprise (RPO) | Combien de travail récent pouvez-vous vous permettre de perdre ? | La fréquence de vos sauvegardes |
| Objectif de temps de reprise (RTO) | Combien de temps pouvez-vous vous passer des données ? | La vitesse à laquelle vous pouvez restaurer, et depuis où |

Un dossier de documents partagés peut accepter un RPO d'un jour et un RTO d'une heure. La base de commandes d'une boutique peut exiger un RPO de quelques minutes. Une photothèque peut accepter un jour d'indisponibilité. Des données différentes, des chiffres différents : fixez-les par jeu de données, pas par machine.

La profondeur de l'historique compte aussi. Si une corruption est remarquée au bout de trois semaines, un historique de sauvegardes d'une semaine ne sert à rien. La durée pendant laquelle vous gardez les anciennes versions, c'est la **politique de rétention**.

## La règle 3-2-1

La règle empirique habituelle :

- **3** copies des données : l'original et deux sauvegardes ;
- sur **2** types de stockage, pour qu'une même panne ne touche pas les deux ;
- dont **1** hors site, hors d'atteinte d'un sinistre local.

Chaque copie devrait constituer son propre **domaine de défaillance** : un disque, un lieu et un jeu d'identifiants différents. Face aux rançongiciels, au moins une copie devrait aussi être hors d'atteinte des machines qu'elle protège : hors ligne, ou sur un stockage où ces machines ne peuvent ni écrire ni supprimer.

## Seule une restauration fait foi

Une tâche de sauvegarde qui signale un succès prouve que quelque chose a été écrit. Seule une restauration, comparée à l'original, prouve que les données reviennent. Les équipes qui ne s'entraînent jamais à restaurer découvrent pendant l'incident qu'une clé manque, qu'un répertoire était exclu, ou qu'une restauration prend trois jours.

Les sauvegardes doivent elles aussi être protégées. Elles contiennent une copie de tout, souvent sur un stockage auquel vous faites moins confiance qu'à l'original : elles sont donc **chiffrées**, et la clé est gardée à un endroit que vous pouvez atteindre quand la machine d'origine a disparu.

## La suite du cours

| Idée | Module |
| --- | --- |
| Un dépôt versionné, chiffré et séparé | 2 et 3 |
| Restaurer et prouver la restauration | 4 |
| Détecter la corruption | 6 |
| Protéger la clé de chiffrement | 7 |
| Plusieurs copies indépendantes, hors site | 8 |
| Politique de rétention | 9 |
| Des sauvegardes qui tournent à l'heure et signalent leurs échecs | 10 |
| Un exercice de reprise complet, mesuré par rapport au RPO et au RTO | 12 |
