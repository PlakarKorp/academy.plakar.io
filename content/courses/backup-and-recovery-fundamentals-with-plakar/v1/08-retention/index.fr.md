---
aliases: ["/courses/protect-data-with-plakar/v1/08-retention/"]
source_hash: "870a38179d7958eb35f356150fc511664986a2228fca94920ce7676e1eb04940"
title: "Rétention : supprimer, élaguer, récupérer l'espace"
layout: "lesson"
weight: 9
summary: "Supprimez des instantanés en toute sécurité, à la main ou selon une politique, et libérez réellement l'espace."
duration_minutes: 40
lab: "container"
concepts: ["retention-policy", "data-minimisation"]
objectives: ["Supprimer des instantanés en toute sécurité", "Écrire et appliquer une politique de rétention", "Récupérer de l'espace de stockage"]
why: "Tout garder pour toujours coûte de l'argent et peut enfreindre la loi : les données personnelles ont souvent une durée de conservation maximale. Garder trop peu vous laisse sans la version dont vous avez besoin. Une politique de rétention, c'est ce compromis mis par écrit, et comme une suppression est irréversible, elle est toujours prévisualisée d'abord."
expected_outcome: "Le plan affiché à blanc correspond à votre politique, et après `-apply` et `maintenance` il ne reste que les instantanés conservés."
check: [{"q": "Après `rm -apply`, quand l'espace disque est-il réellement libéré ?", "options": ["Immédiatement", "Lorsque `maintenance` s'exécute", "À la sauvegarde suivante", "Jamais"], "answer": 1, "explain": "`rm` et `prune` retirent des instantanés ; `maintenance` récupère les fragments qu'aucun instantané n'utilise plus, après un délai de grâce."}, {"q": "Que décrit une politique de rétention ?", "options": ["Ce qu'il faut supprimer", "Ce qu'il faut conserver", "Quand sauvegarder", "Où stocker"], "answer": 1, "explain": "La politique sélectionne les instantanés à conserver ; `prune` supprime le reste."}, {"q": "Vous élaguez le dépôt principal, puis exécutez `sync with` avec le dépôt secondaire. Que se passe-t-il ?", "options": ["Les deux sont élagués", "Les instantanés élagués reviennent depuis le secondaire", "Rien", "Le secondaire est supprimé"], "answer": 1, "explain": "`sync with` copie les instantanés manquants dans les deux sens. Utilisez `sync to`, à sens unique, et élaguez chaque dépôt séparément."}]
troubleshoot: ["`prune` ne supprime rien : sans `-apply`, il ne fait qu'afficher le plan.", "Tous les instantanés `hist` portent la date du jour : l'horodatage était vide. Vérifiez que la commande `date` de la boucle affiche bien une date.", "`maintenance` libère peu d'espace : les fragments sont encore utilisés par d'autres instantanés."]
---

Supprimer se fait en deux temps. `rm` ou `prune` retire des instantanés ; les fragments qu'ils référençaient restent en place jusqu'à ce que `maintenance` constate qu'ils ne sont plus référencés et les récupère. `rm` comme `prune` fonctionnent à blanc tant que vous ne passez pas `-apply`.

## À la main : rm

```sh
$ plakar at @lab rm <id>                        # affiche ce qui serait supprimé
$ plakar at @lab rm -apply <id>                 # supprime pour de bon
$ plakar at @lab rm -before 30d -tag daily      # les options de requête choisissent les victimes
```

## Selon une politique : prune

Une politique décrit ce qu'il faut **conserver** ; `prune` supprime tout le reste et indique pour chaque instantané pourquoi il est conservé ou supprimé.

```sh
$ plakar policy add weekly
$ plakar policy set weekly weeks=12 per-week=1    # un par semaine, sur 12 semaines
$ plakar policy show weekly
$ plakar at @lab prune -policy weekly           # à blanc : "would keep N and delete M"
$ plakar at @lab prune -policy weekly -apply
```

Les options d'une politique sont les règles de temps du module 5, sans le tiret. Une règle sans plafond conserve tous les instantanés de sa fenêtre : `days=7` garde tout ce qui date des sept derniers jours. Laissez `since` et `before` hors des politiques : ce sont des filtres, enregistrés comme une date fixe au moment du `policy set`, et les instantanés qui en sortent ne sont jamais candidats à la suppression. Les options passées en ligne de commande remplacent la politique le temps d'une exécution, par exemple `prune -policy weekly -tag daily`. Utilisez `-group-by name` (ou `job`, `tag`, `root`…) pour appliquer les règles séparément à chaque ensemble de sauvegardes d'un dépôt partagé.

## Récupérer l'espace

```sh
$ plakar at @lab maintenance
```

`maintenance` marque les données qu'aucun instantané n'utilise et les supprime lors d'une exécution ultérieure, après un délai de grâce de 7 jours : l'espace n'est donc pas libéré tout de suite. Lancez-la après un élagage, pas après chaque sauvegarde. Chaque dépôt est élagué et entretenu séparément : élaguer `lab` ne touche pas à `lab2`.
