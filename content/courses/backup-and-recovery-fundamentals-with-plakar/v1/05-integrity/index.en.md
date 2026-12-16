---
aliases: ["/courses/protect-data-with-plakar/v1/05-integrity/"]
title: "Verify integrity"
layout: "lesson"
weight: 6
summary: "Prove the store is intact, and see what Plakar does when it is not."
duration_minutes: 30
lab: "container"
concepts: ["integrity", "bit-rot", "tamper-evidence"]
objectives: ["Verify a store fully and quickly", "Recognise how corruption is reported", "Explain why independent copies are needed"]
why: "Disks fail quietly, files rot, and attackers tamper. Without verification, damage is discovered on the day of the restore, which is the worst day to find out. Plakar authenticates every chunk, so damage is detectable; checking regularly turns detectable into detected."
expected_outcome: "A full `check` exits 0 on the lab store and fails with a non-zero status on the damaged copy."
check: [{"q": "What does `check -fast` skip?", "options": ["Nothing, it is just optimised", "Reading and authenticating the data itself", "Snapshot metadata", "Encryption"], "answer": 1, "explain": "`-fast` verifies structure only. Damage inside a data chunk can pass unnoticed."}, {"q": "Which exit status reports corrupted data?", "options": ["1", "65", "66", "77"], "answer": 1, "explain": "65 is a data integrity failure. 77 is a passphrase or key problem, 66 a store that cannot be opened."}, {"q": "Why can one damaged chunk affect several snapshots?", "options": ["Snapshots are copies of each other", "Deduplication shares chunks between snapshots", "Checks are global", "It cannot"], "answer": 1, "explain": "A chunk stored once is referenced by every snapshot that contains it."}]
troubleshoot: ["A full check takes long: it reads all stored data. Use `-fast` or `backup -check` daily and a full check weekly.", "The damaged copy still passes: the bytes you overwrote fell in a part of the file no snapshot reads, such as padding. Damage another spot, for example the middle of the file."]
---

Every chunk carries a MAC computed with the store's key, so tampering or bit rot is detectable, not silent. `check` is how you ask.

```sh
$ plakar at $S check                         # every snapshot, full MAC verification
$ plakar at $S check <id>                    # one snapshot
$ plakar at $S check -fast -latest           # structure only, no MACs: quick sanity check
$ plakar at $S check <id>:$HOME/plakar-lab/data/docs   # one path in one snapshot
$ plakar at $S backup -check ~/plakar-lab/data         # verify right after writing
```

`-fast` confirms the snapshot structure is consistent but does not read and authenticate data. Schedule a full `check` regularly, e.g. weekly, and `-fast` or `backup -check` daily.

Exit status tells a script what happened: 0 is clean, 65 (`EX_DATAERR`) means corrupted data, 77 a passphrase or key problem, 66 a store that cannot be opened.
