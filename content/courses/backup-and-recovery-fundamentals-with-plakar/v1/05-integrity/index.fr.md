---
aliases: ["/courses/protect-data-with-plakar/v1/05-integrity/"]
source_hash: "250ba45e42b44a1eef67d8185feb7dea57d6bb7cbf5ba87661840208f002ca5f"
title: "Vérifier l'intégrité"
layout: "lesson"
weight: 6
summary: "Prouver que le dépôt est intact, et voir ce que fait Plakar quand il ne l'est pas."
duration_minutes: 30
lab: "container"
concepts: ["integrity", "bit-rot", "tamper-evidence"]
objectives: ["Vérifier un dépôt de façon complète et de façon rapide", "Reconnaître la façon dont une corruption est signalée", "Expliquer pourquoi des copies indépendantes sont nécessaires"]
why: "Les disques tombent en panne sans bruit, les fichiers se dégradent et les attaquants falsifient. Sans vérification, les dommages sont découverts le jour de la restauration, le pire jour pour l'apprendre. Plakar authentifie chaque fragment, donc les dommages sont détectables ; vérifier régulièrement transforme le détectable en détecté."
expected_outcome: "Un `check` complet se termine avec 0 sur le dépôt du TP et échoue avec un code non nul sur la copie endommagée."
check: [{"q": "Qu'est-ce que `check -fast` saute ?", "options": ["Rien, c'est juste optimisé", "La lecture et l'authentification des données elles-mêmes", "Les métadonnées des instantanés", "Le chiffrement"], "answer": 1, "explain": "`-fast` ne vérifie que la structure. Des dommages à l'intérieur d'un fragment de données peuvent passer inaperçus."}, {"q": "Quel code de sortie signale des données corrompues ?", "options": ["1", "65", "66", "77"], "answer": 1, "explain": "65 est un échec d'intégrité des données. 77 est un problème de phrase secrète ou de clé, 66 un dépôt qui ne peut pas être ouvert."}, {"q": "Pourquoi un seul fragment endommagé peut-il affecter plusieurs instantanés ?", "options": ["Les instantanés sont des copies les uns des autres", "La déduplication partage les fragments entre instantanés", "Les vérifications sont globales", "C'est impossible"], "answer": 1, "explain": "Un fragment stocké une seule fois est référencé par chaque instantané qui le contient."}]
troubleshoot: ["Une vérification complète est longue : elle lit toutes les données stockées. Utilisez `-fast` ou `backup -check` chaque jour et une vérification complète chaque semaine.", "La copie endommagée passe quand même : les octets que vous avez écrasés sont tombés dans une partie du fichier qu'aucun instantané ne lit, comme du remplissage. Endommagez un autre endroit, par exemple le milieu du fichier."]
---

Chaque fragment porte un MAC calculé avec la clé du dépôt : une falsification ou une dégradation des données est donc détectable, et non silencieuse. `check` est la commande pour le demander.

```sh
$ plakar at $S check                         # tous les instantanés, vérification complète des MAC
$ plakar at $S check <id>                    # un seul instantané
$ plakar at $S check -fast -latest           # structure seulement, sans MAC : contrôle rapide
$ plakar at $S check <id>:$HOME/plakar-lab/data/docs   # un chemin dans un instantané
$ plakar at $S backup -check ~/plakar-lab/data         # vérifier juste après l'écriture
```

`-fast` confirme que la structure de l'instantané est cohérente mais ne lit ni n'authentifie les données. Planifiez un `check` complet régulièrement, par exemple chaque semaine, et `-fast` ou `backup -check` chaque jour.

Le code de sortie indique à un script ce qui s'est passé : 0 signifie que tout est sain, 65 (`EX_DATAERR`) des données corrompues, 77 un problème de phrase secrète ou de clé, 66 un dépôt qui ne peut pas être ouvert.
