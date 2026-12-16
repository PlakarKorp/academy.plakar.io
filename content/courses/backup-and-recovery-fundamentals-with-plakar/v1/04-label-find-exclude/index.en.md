---
aliases: ["/courses/protect-data-with-plakar/v1/04-label-find-exclude/"]
title: "Label, find, compare, exclude"
layout: "lesson"
weight: 5
summary: "Give snapshots metadata you can query later, find files across history, compare snapshots, and keep junk out."
duration_minutes: 40
lab: "container"
concepts: ["metadata", "selection", "exclusion"]
objectives: ["Attach metadata to snapshots and query it", "Find files across history and compare snapshots", "Exclude files safely and verify the rules"]
why: "During an incident, finding the right snapshot quickly is part of recovery time. Labels such as job and tag also drive retention later. Exclusions keep caches and temporary files out, but a wrong rule silently drops data from every future backup, so rules are always checked before use."
expected_outcome: "`ls -tag daily` shows exactly the daily snapshots, and a dry run with your ignore file lists no `tmp/` entry and no `.bin` file."
check: [{"q": "What does `-days 7 -per-day 1` select?", "options": ["Everything from the last 7 days plus one per day forever", "At most one snapshot per day over the last 7 days", "Exactly seven snapshots", "The newest snapshot only"], "answer": 1, "explain": "Within one time unit, the window and the per-bucket cap form a single rule."}, {"q": "How do you list every snapshot except those tagged `daily`?", "options": ["`ls -tag -daily`", "`ls -tag '!daily'`", "`ls -exclude daily`", "`ls -not daily`"], "answer": 1, "explain": "A `!` prefix negates a tag. Quote it so your shell leaves it alone."}, {"q": "Why run `backup -dry-run` after changing ignore rules?", "options": ["It makes the next backup faster", "A wrong rule silently removes data from every future snapshot", "It is required by Plakar", "It cleans the cache"], "answer": 1, "explain": "Nothing warns you about data you excluded. The dry run is the only place you see it."}]
troubleshoot: ["`locate` finds nothing: quote the pattern, otherwise your shell expands it first.", "An ignore rule has no effect: rules use gitignore syntax; directories need a trailing slash."]
---

## Snapshot metadata

`backup` accepts labels that are stored in the snapshot and usable as filters everywhere:

```sh
$ plakar at $S backup -tag lab,daily -name docs -job nightly ~/plakar-lab/data/docs
$ plakar at $S ls -tags
```

| Flag | Typical use |
| --- | --- |
| `-tag a,b` | Free-form labels; also settable via `PLAKAR_TAGS` |
| `-name` | What was backed up (`docs`, `postgres-main`) |
| `-job` | Which scheduled job produced it |
| `-category`, `-environment`, `-perimeter` | Classification: e.g. `db`, `prod`, `eu-west` |

## Query flags

`ls`, `check`, `locate`, `mount`, `sync` and `prune` share the same selection flags (`plakar help query`); `rm` takes the filters only. Matchers select, filters narrow:

| Kind | Flags | Combined as |
| --- | --- | --- |
| Time rules, one per unit | `-days n` = the last n days; `-per-day m` = at most m per day. Same for minutes, hours, weeks, months, years, and weekdays (`-mondays`, `-per-monday`…) | Within a unit, both apply together: `-days 7 -per-day 1` = one per day for the last 7 days. Rules of different units are unioned |
| Filters | `-tag`, `-name`, `-job`, `-category`, `-environment`, `-perimeter`, `-root`, `-since`, `-before`, `-latest` | Intersection |

With no time rule, every snapshot is selected, then filtered.

`-since` and `-before` take dates (`2026-12-01`) or human durations (`7d`, `2h30m`, `"a month"`). Prefix a tag with `!` to exclude it: `-tag '!daily'`.

## Find and compare

```sh
$ plakar at $S locate '*.go'                        # every match, every snapshot
$ plakar at $S locate -snapshot <id> 'note1*'
$ plakar at $S diff <id1> <id2>                     # root directories
$ plakar at $S diff -highlight <id1>:$HOME/plakar-lab/data/docs/note1.md <id2>:$HOME/plakar-lab/data/docs/note1.md
```

Quote `locate` patterns so your shell does not expand them.

## Exclude files

Exclusions use gitignore syntax:

```sh
$ plakar at $S backup -ignore 'tmp/' -ignore '*.tmp' ~/plakar-lab/data
$ plakar at $S backup -ignore-file ~/plakar-lab/.plakarignore ~/plakar-lab/data
$ plakar at $S backup -dry-run -ignore-file ~/plakar-lab/.plakarignore ~/plakar-lab/data
```

`-dry-run` prints what would be included and writes nothing. Use it every time you change exclusion rules.
