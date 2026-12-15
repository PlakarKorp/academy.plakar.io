---
aliases: ["/courses/protect-data-with-plakar/v1/"]
title: "Backup and recovery fundamentals"
layout: "course-version"
summary: "Backup, restore, integrity, retention and scheduling, practised end to end with Plakar, an open-source backup tool, on your own machine."
level: "beginner"
duration_hours: 9
prerequisites: ["Comfortable with a Unix shell: files, directories, environment variables"]
objectives: ["Explain the 3-2-1 rule, RPO and RTO, and apply them with independent stores", "Back up, restore and prove a restore is identical to the source", "Detect corruption and explain why independent copies matter", "Protect encryption keys without exposing them", "Write, preview and apply a retention policy", "Schedule verified backups and make failures visible"]
skills: ["Backup", "Restore and restore drills", "Integrity verification", "Key management", "Off-site replication", "Retention policies", "Scheduling and monitoring"]
plakar: ">=1.1.8 <1.2"
teacher_resources: true
certificate: "none"
version: "1.0.0"
status: "published"
---

Eleven modules and a capstone project take you from the basics of backup to running scheduled, verified, multi-copy backups with a retention policy. The first module needs no software; each of the others is a short explanation, a worked walkthrough, then exercises. Teachers get worked solutions through the Educator Program.

**Audience.** Comfortable with a Unix shell. No prior Plakar or backup-tool knowledge needed.

**Version.** Plakar Community v1.1.8 (the current stable release). Commands and flags follow the v1.1.8 manual pages; run `plakar help <command>` to check them on your install.

**Time.** About 7 hours for the eleven modules (30 to 50 minutes each), plus 1–2 hours for the capstone.

## Conventions

- `$` lines are commands you type. Lines without `$` are output or file content.
- `<id>` stands for a snapshot ID printed by `plakar ls`. A short prefix is enough.
- Exercises are graded: ★ direct practice, ★★ combine commands, ★★★ think it through.
