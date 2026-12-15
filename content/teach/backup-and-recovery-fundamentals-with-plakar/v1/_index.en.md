---
aliases: ["/teach/protect-data-with-plakar/v1/"]
title: "Teaching guide: Backup and recovery fundamentals"
layout: "teaching-guide"
course: "/courses/backup-and-recovery-fundamentals-with-plakar"
version: "v1"
summary: "Lesson plans, durations, classroom setup and assessment guidance for version 1 of the course."
---

## Classroom setup

- **Machines.** One Linux or macOS machine per student, or a Linux virtual machine. Windows students can use WSL 2. Lessons 10 and 11 need systemd and SSH, which is easiest in a Linux virtual machine.
- **Software.** Plakar v1.1.8 or later in the v1.1 series, installed before the first session. Lesson 2 lists the install commands per platform.
- **Network.** Lessons 1 to 10 work without internet once Plakar is installed. Lesson 11 installs an integration package from the Plakar package server, which needs internet and a free login, or a package prepared in advance.
- **Disk.** About 200 MB free per student for the lab directory and stores.
- **Data.** Students only ever use the lab directory created in lesson 2. Remind them not to point the commands at real data.

## Suggested schedule

The course fits in six sessions of 90 minutes, plus the capstone as a graded project:

| Session | Lessons |
| --- | --- |
| 1 | 1 and 2 |
| 2 | 3 and 4 |
| 3 | 5 and 6 |
| 4 | 7 and 8 |
| 5 | 9 and 10 |
| 6 | 11, then capstone briefing |
| Project | Capstone, 1 to 2 weeks, graded |

## Assessment guidelines

Exercises are formative. Students can check their own work against each lesson's expected outcome and knowledge check.

For summative assessment, use the capstone. Grade it on evidence the student produces: their runbook, their stores, and a short oral walkthrough of the recovery drill. Suggested criteria:

| Criterion | What to look for |
| --- | --- |
| Correctness | Stores, sources, schedule and policies work as specified; `check` passes on both stores |
| Evidence | The recovery drill is documented with commands, checksums before and after, and measured times |
| Understanding | The student can explain 3-2-1, RPO and RTO, and why each choice in their setup was made |
| Key handling | No passphrase in shell history, unit files or committed configuration |
| Safety | Retention policies were dry-run before being applied; no real data was put at risk |

Module-by-module rubrics and an automated grader for the checkable exercises are in preparation.

## Instructor materials

Worked solutions for every exercise and the capstone's reference setup are available to teachers through the [Educator Program](../../../educators/). They are not published on this site.

## Printing

Every lesson prints cleanly from the browser: navigation and buttons are hidden, and exercises and knowledge checks are kept.
