---
aliases: ["/courses/protect-data-with-plakar/v1/09-scheduling/"]
title: "Schedule it"
layout: "lesson"
weight: 10
summary: "Backups that run without you, catch up after downtime, and fail loudly."
duration_minutes: 40
lab: "vm"
concepts: ["automation", "monitoring"]
objectives: ["Write a backup job script", "Schedule it with systemd or cron", "Make failures visible"]
why: "Backups that depend on someone remembering stop happening. A schedule makes them routine; reporting failures makes sure someone notices when routine breaks. A timer that catches up after downtime covers the laptop that was closed at 2 a.m."
expected_outcome: "Two scheduled runs appear in the journal, and each adds a `nightly` snapshot to both stores."
check: [{"q": "What does `Persistent=true` do in a systemd timer?", "options": ["Keeps the service running", "Runs a missed job at the next start", "Stores logs forever", "Retries on failure"], "answer": 1, "explain": "If the machine was off at the scheduled time, the job runs once it is back."}, {"q": "Why start the job script with `set -e`?", "options": ["For speed", "The first failure stops the script and its exit status reaches the scheduler", "It enables encryption", "It hides errors"], "answer": 1, "explain": "Without it, a failed backup followed by a successful command reports success."}, {"q": "Why is the full check in a weekly job, not the nightly one?", "options": ["It needs root", "It reads all data and is slow; daily is not needed", "It cannot run at night", "It deletes snapshots"], "answer": 1, "explain": "Expensive verification and maintenance run weekly; the nightly job stays short."}]
troubleshoot: ["The user timer does not run while you are logged out: `loginctl enable-linger $USER`.", "`plakar` not found inside the unit: systemd uses a minimal `PATH`; use the absolute path.", "The job waits for a passphrase: the store needs `passphrase_cmd` (Module 7)."]
---

Prerequisite: the store unlocks without a prompt (`passphrase_cmd`, Module 7). A scheduled job cannot type a passphrase.

## A job script

Keep the logic in one script; let the scheduler only call it. `set -e` stops at the first failure so the non-zero exit status reaches the scheduler.

```sh
#!/bin/sh
# ~/bin/plakar-nightly
set -eu
plakar at @lab backup -check -tag nightly -job nightly @labdata
plakar at @lab sync -since 2d to @lab2
```

## systemd timer (Linux, recommended)

A timer with `Persistent=true` runs a missed job at the next boot; cron does not.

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
$ systemctl --user start plakar-nightly.service      # run once now
$ journalctl --user -u plakar-nightly.service
$ loginctl enable-linger $USER                       # run user timers while logged out
```

System-wide units go in `/etc/systemd/system/` and run as root with root's `~/.config/plakar`; add `User=` to run as someone else. On a laptop, `ConditionACPower=true` in `[Unit]` skips runs on battery.

## cron (simplest)

```cron
0 2 * * * $HOME/bin/plakar-nightly >> $HOME/plakar-nightly.log 2>&1
```

macOS uses launchd and Windows uses Task Scheduler; the Plakar docs have a guide for each. The job script stays the same.
