---
aliases: ["/courses/protect-data-with-plakar/v1/08-retention/"]
title: "Retention: delete, prune, reclaim"
layout: "lesson"
weight: 9
summary: "Remove snapshots safely, by hand or by policy, and actually free the space."
duration_minutes: 40
lab: "container"
concepts: ["retention-policy", "data-minimisation"]
objectives: ["Delete snapshots safely", "Write and apply a retention policy", "Reclaim storage space"]
why: "Keeping everything forever costs money and can break the law: personal data often has a maximum retention period. Keeping too little leaves you without the version you need. A retention policy is that trade-off written down, and since deletion cannot be undone, it is always previewed first."
expected_outcome: "The dry-run plan matches your policy, and after `-apply` and `maintenance` only the kept snapshots remain."
check: [{"q": "After `rm -apply`, when is disk space actually freed?", "options": ["Immediately", "When `maintenance` runs", "At the next backup", "Never"], "answer": 1, "explain": "`rm` and `prune` remove snapshots; `maintenance` reclaims chunks no snapshot uses any more, after a grace period."}, {"q": "What does a retention policy describe?", "options": ["What to delete", "What to keep", "When to back up", "Where to store"], "answer": 1, "explain": "The policy selects the snapshots to keep; `prune` deletes the rest."}, {"q": "You prune the primary, then run `sync with` the secondary. What happens?", "options": ["Both are pruned", "The pruned snapshots come back from the secondary", "Nothing", "The secondary is deleted"], "answer": 1, "explain": "`sync with` copies missing snapshots in both directions. Use one-way `sync to` and prune each store on its own."}]
troubleshoot: ["`prune` deletes nothing: without `-apply` it only shows the plan.", "All the `hist` snapshots show today's date: the timestamp was empty. Check that the `date` command in the loop prints a date.", "`maintenance` frees little: the chunks are still used by other snapshots."]
---

Deleting is two steps. `rm` or `prune` removes snapshots; the chunks they referenced stay until `maintenance` finds them unreferenced and reclaims them. Both `rm` and `prune` are dry runs unless you pass `-apply`.

## By hand: rm

```sh
$ plakar at @lab rm <id>                        # show what would go
$ plakar at @lab rm -apply <id>                 # do it
$ plakar at @lab rm -before 30d -tag daily      # query flags select the victims
```

## By policy: prune

A policy describes what to **keep**; `prune` deletes everything else and prints why each snapshot is kept or deleted.

```sh
$ plakar policy add weekly
$ plakar policy set weekly weeks=12 per-week=1    # one per week, last 12 weeks
$ plakar policy show weekly
$ plakar at @lab prune -policy weekly           # dry run: "would keep N and delete M"
$ plakar at @lab prune -policy weekly -apply
```

Policy options are the time rules of Module 5 without the dash. A rule without a cap keeps every snapshot in its window: `days=7` keeps all of the last seven days. Keep `since` and `before` out of policies: they are filters, stored as a fixed date when you run `policy set`, and snapshots outside them are never considered for deletion. Flags on the command line override the policy for one run, e.g. `prune -policy weekly -tag daily`. Use `-group-by name` (or `job`, `tag`, `root`…) to apply the rules separately to each backup set in a shared store.

## Reclaim space

```sh
$ plakar at @lab maintenance
```

`maintenance` marks the data no snapshot uses and deletes it on a later run, after a grace period of 7 days, so space is not freed at once. Run it after pruning, not after every backup. Each store is pruned and maintained on its own: pruning `lab` does not touch `lab2`.
