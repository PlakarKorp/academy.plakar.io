---
aliases: ["/courses/protect-data-with-plakar/v1/09-scheduling/"]
source_hash: "f844e2148272820457e1bae14cdfe8efa64c005dd0ffb647e9e6d025a736b8e9"
title: "Planifiez-le"
layout: "lesson"
weight: 10
summary: "Des sauvegardes qui tournent sans vous, rattrapent les interruptions et échouent bruyamment."
duration_minutes: 40
lab: "vm"
concepts: ["automation", "monitoring"]
objectives: ["Écrire un script de tâche de sauvegarde", "Le planifier avec systemd ou cron", "Rendre les échecs visibles"]
why: "Les sauvegardes qui dépendent de la mémoire de quelqu'un finissent par ne plus être faites. Une planification en fait une routine ; signaler les échecs garantit que quelqu'un remarque quand la routine se casse. Un minuteur qui rattrape les exécutions manquées couvre l'ordinateur portable qui était fermé à 2 h du matin."
expected_outcome: "Deux exécutions planifiées apparaissent dans le journal, et chacune ajoute un instantané `nightly` aux deux dépôts."
check: [{"q": "Que fait `Persistent=true` dans un minuteur systemd ?", "options": ["Maintient le service en marche", "Exécute une tâche manquée au démarrage suivant", "Conserve les journaux pour toujours", "Réessaie en cas d'échec"], "answer": 1, "explain": "Si la machine était éteinte à l'heure prévue, la tâche s'exécute dès qu'elle redémarre."}, {"q": "Pourquoi commencer le script de la tâche par `set -e` ?", "options": ["Pour la rapidité", "Le premier échec arrête le script et son code de sortie remonte au planificateur", "Cela active le chiffrement", "Cela masque les erreurs"], "answer": 1, "explain": "Sans cela, une sauvegarde en échec suivie d'une commande réussie signale un succès."}, {"q": "Pourquoi la vérification complète est-elle dans une tâche hebdomadaire et non dans la tâche nocturne ?", "options": ["Elle nécessite les droits root", "Elle lit toutes les données et elle est lente ; un rythme quotidien n'est pas nécessaire", "Elle ne peut pas s'exécuter la nuit", "Elle supprime des instantanés"], "answer": 1, "explain": "Les vérifications coûteuses et la maintenance s'exécutent chaque semaine ; la tâche nocturne reste courte."}]
troubleshoot: ["Le minuteur utilisateur ne s'exécute pas quand vous êtes déconnecté : `loginctl enable-linger $USER`.", "`plakar` introuvable dans l'unité : systemd utilise un `PATH` minimal ; utilisez le chemin absolu.", "La tâche attend une phrase secrète : le dépôt a besoin de `passphrase_cmd` (module 7)."]
---

Prérequis : le dépôt se déverrouille sans demander de phrase secrète (`passphrase_cmd`, module 7). Une tâche planifiée ne peut pas taper de phrase secrète.

## Un script de tâche

Gardez la logique dans un seul script ; le planificateur ne fait que l'appeler. `set -e` s'arrête au premier échec, de sorte que le code de sortie non nul remonte au planificateur.

```sh
#!/bin/sh
# ~/bin/plakar-nightly
set -eu
plakar at @lab backup -check -tag nightly -job nightly @labdata
plakar at @lab sync -since 2d to @lab2
```

## Minuteur systemd (Linux, recommandé)

Un minuteur avec `Persistent=true` exécute une tâche manquée au démarrage suivant ; cron ne le fait pas.

```ini
# ~/.config/systemd/user/plakar-nightly.service
[Unit]
Description=Plakar nightly backup
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
ExecStart=%h/bin/plakar-nightly
```

```ini
# ~/.config/systemd/user/plakar-nightly.timer
[Timer]
OnCalendar=*-*-* 02:00:00
Persistent=true

[Install]
WantedBy=timers.target
```

```sh
$ systemctl --user daemon-reload
$ systemctl --user enable --now plakar-nightly.timer
$ systemctl --user list-timers plakar-nightly.timer
$ systemctl --user start plakar-nightly.service      # exécuter une fois maintenant
$ journalctl --user -u plakar-nightly.service
$ loginctl enable-linger $USER                       # exécuter les minuteurs utilisateur même déconnecté
```

Les unités système se placent dans `/etc/systemd/system/` et s'exécutent en root, avec le `~/.config/plakar` de root ; ajoutez `User=` pour les exécuter sous un autre compte. Sur un ordinateur portable, `ConditionACPower=true` dans `[Unit]` saute les exécutions sur batterie.

## cron (le plus simple)

```cron
0 2 * * * $HOME/bin/plakar-nightly >> $HOME/plakar-nightly.log 2>&1
```

macOS utilise launchd et Windows le Planificateur de tâches ; la documentation de Plakar propose un guide pour chacun. Le script de la tâche reste le même.
