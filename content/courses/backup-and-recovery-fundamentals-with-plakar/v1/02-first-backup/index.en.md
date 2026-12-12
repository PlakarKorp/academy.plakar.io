---
aliases: ["/courses/protect-data-with-plakar/v1/02-first-backup/"]
title: "Your first backup"
layout: "lesson"
weight: 2
summary: "Take snapshots, list them, browse inside them, and see deduplication at work."
duration_minutes: 30
lab: "container"
concepts: ["snapshot", "recovery-point-objective", "content-defined-chunking"]
objectives: ["Take, list and inspect snapshots", "Measure deduplication on repeated backups", "Find files a backup could not read"]
why: "A snapshot is a point in time you can return to. How often you take them decides how much work you can lose: the recovery point objective (RPO). Deduplication is what makes frequent snapshots affordable, because unchanged data is never stored twice."
expected_outcome: "`plakar at $S ls` lists at least three snapshots, and the store grew far less than three times the size of the dataset."
check: [{"q": "You back up an unchanged directory a second time. What does the store gain?", "options": ["A full second copy", "Almost nothing: only the snapshot's metadata", "Half a copy", "Nothing at all, the backup is refused"], "answer": 1, "explain": "Every chunk is already in the store, so only metadata describing the new snapshot is written."}, {"q": "Where do you find files that could not be read during a backup?", "options": ["`plakar check`", "`plakar info -errors <id>`", "`plakar ls -recursive`", "Nowhere, the backup fails"], "answer": 1, "explain": "The backup completes and records what it skipped. `info -errors` lists those files."}, {"q": "One byte is inserted at the start of a 20 MB file. What does the next backup store?", "options": ["The whole file again", "Only the chunks around the change", "Nothing", "A diff file"], "answer": 1, "explain": "Chunk boundaries follow the content, so they realign after the insertion. Fixed-size blocks would all shift."}]
troubleshoot: ["`ls <id>:path` shows nothing: paths in a snapshot are absolute. Use `$HOME/...`, not `~/...` inside the quotes.", "Permission errors during backup: check them with `info -errors`, and run the backup as a user who can read the files."]
---

## Take a snapshot

```sh
$ plakar at $S backup ~/plakar-lab/data
```

With no path, `backup` snapshots the current directory. Add `-check` to verify the snapshot right after it is written; worth doing on any scheduled job.

## List snapshots and their content

```sh
$ plakar at $S ls                                   # all snapshots, short IDs
$ plakar at $S ls -uuid                             # full IDs
$ plakar at $S ls <id>                              # top of a snapshot
$ plakar at $S ls -recursive <id>:$HOME/plakar-lab/data/docs
```

Paths inside a snapshot are the absolute paths that were backed up, so `<id>:/path` always starts at `/`.

## Inspect

```sh
$ plakar at $S info          # the store: configuration, encryption, sizes
$ plakar at $S info <id>     # one snapshot: metadata, size, counts
$ plakar at $S info -errors <id>   # files that could not be read during backup
```

A backup that hit unreadable files still completes. `info -errors` is how you find out what was skipped.
