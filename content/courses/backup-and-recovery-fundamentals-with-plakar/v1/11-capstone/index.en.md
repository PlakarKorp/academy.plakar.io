---
aliases: ["/courses/protect-data-with-plakar/v1/11-capstone/"]
title: "Capstone: back up a real machine"
layout: "lesson"
weight: 11
summary: "Design a setup you would trust with a real machine, then prove it by recovering from a simulated loss."
duration_minutes: 120
lab: "vm"
concepts: ["backup-architecture", "disaster-recovery"]
objectives: ["Design and run a complete backup setup", "Recover from a simulated loss", "Measure recovery time and document it"]
why: "Each lesson covered one piece. A real setup needs all of them at once, and only a recovery drill shows whether they fit together. The number you leave with, how long a full recovery takes, is one most organisations do not know."
expected_outcome: "A one-page runbook and a measured recovery time from the off-site copy alone."
check: []
troubleshoot: []
---

Build a backup setup you would trust with your own laptop or a small server, then prove it works by recovering from a simulated loss. Budget 1–2 hours.

## Requirements

- [ ] Two stores in different failure domains: one local or on a NAS, one off-site (S3, SFTP to another host, or a `.ptar` on removable media you rotate).
- [ ] Each store has its own passphrase, provided by `passphrase_cmd` from a secret manager. Nothing secret in shell history or unit files.
- [ ] At least two named sources with their own `-job` and tags, e.g. `home` and `etc`, with a tested ignore file.
- [ ] A nightly job: `backup -check` of each source, then `sync to` the off-site store.
- [ ] A weekly job: full `check` of both stores, `prune -policy` on each with its own policy, then `maintenance`.
- [ ] Off-site keeps more history than local; both policies dry-run reviewed before the first `-apply`.
- [ ] Failures are visible: the scheduler reports a failed unit, and you know where the logs are.

## Recovery drill

1. Pick a directory you back up and record a checksum of its tree: `find <dir> -type f -exec sha256sum {} + | sort > /tmp/before.txt`.
2. Pretend the primary store is lost: rename its directory, or `plakar store set` it to a bogus location.
3. From the off-site store only, restore the directory to a scratch location.
4. Recompute checksums on the restored tree and compare with `/tmp/before.txt`.
5. Rebuild the primary: create a fresh store, `sync from` the off-site, full `check`, point the store name back at it.
6. Time each step. Recovery time is a number you should know before you need it.

## Deliverable

A one-page runbook: store names and locations, where each passphrase lives, schedule, policies, how to restore one file, how to restore everything, and the measured recovery time.
