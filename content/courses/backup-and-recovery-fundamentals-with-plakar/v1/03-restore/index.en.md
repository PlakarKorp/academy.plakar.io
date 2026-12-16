---
aliases: ["/courses/protect-data-with-plakar/v1/03-restore/"]
title: "Getting data back"
layout: "lesson"
weight: 4
summary: "Restore a whole snapshot, a single file, or just read a file, without disturbing the live data. A backup you have never restored is a hypothesis."
duration_minutes: 40
lab: "container"
concepts: ["recovery-time-objective", "restore-drill"]
objectives: ["Restore a snapshot, a directory or a single file", "Export data as an archive", "Prove a restore is identical to the original"]
why: "Nobody needs backups; everybody needs restores. The time a restore takes is the recovery time objective (RTO), and a backup that was never restored is a hypothesis. Regular restore drills are how teams find out, in advance, that something is missing."
expected_outcome: "A deleted note is restored byte-identical, and a full restore to `/tmp/drill` matches the live tree with `diff -r`."
check: [{"q": "Why always pass `-to` to `restore`?", "options": ["It is faster", "Without it, files land in a new directory under wherever you are", "It encrypts the output", "It is required by the command"], "answer": 1, "explain": "Without `-to`, `restore` creates a `plakar-<date>` directory under the current one: easy to lose track of, and easy to fill a disk with."}, {"q": "A colleague needs a few files as a single attachment. Which command?", "options": ["`plakar restore`", "`plakar archive -format zip`", "`plakar cat`", "`plakar sync`"], "answer": 1, "explain": "`archive` produces a tarball or zip of any path in a snapshot."}, {"q": "When has a restore drill succeeded?", "options": ["When `restore` exits 0", "When files appear in the target", "When the restored tree is identical to the source, for example `diff -r` prints nothing", "When the store is smaller"], "answer": 2, "explain": "Only a comparison proves the content is right. An exit status says the command ran."}]
troubleshoot: ["You want predictable modes on restored files: add `-skip-permissions`.", "`mount` fails: install FUSE (`fuse3` on Linux, macFUSE on macOS), or browse with `plakar ui` instead.", "`ui` on a remote machine: run it with `-addr localhost:9090 -no-spawn` and open an SSH tunnel to that port."]
---

## Five ways out

| Need | Command |
| --- | --- |
| Whole snapshot to a directory | `plakar at $S restore -to /tmp/r <id>` |
| One file or subtree | `plakar at $S restore -to /tmp/r <id>:$HOME/plakar-lab/data/docs` |
| Print a file | `plakar at $S cat <id>:$HOME/plakar-lab/data/docs/note1.md` |
| A tar / tar.gz / zip to hand to someone | `plakar at $S archive -format tarball -output docs.tar.gz <id>:$HOME/plakar-lab/data/docs` |
| Browse read-only | `plakar at $S mount -to ~/mnt` (FUSE) or `plakar at $S ui` (web) |

Always pass `-to`. Without it, `restore` writes into a new `plakar-<date>` directory under the current one, and without a snapshot ID it restores the whole latest snapshot. Both are easy to trigger by accident; `-to` says where the data goes.

`restore` writes the contents of the selected path into the target: `-to /tmp/r <id>:$HOME/plakar-lab/data/docs` puts the notes directly in `/tmp/r`, and a whole snapshot lands as `/tmp/r/docs`, `/tmp/r/media`…

Useful extras:

- `restore -skip-permissions` ignores the stored modes and uses defaults (0750 dirs, 0640 files).
- `cat -highlight` adds syntax highlighting; `cat -decompress` un-gzips `.gz` files on the fly.
- `archive -rebase` strips the leading path so the archive starts at the selected directory.
- `ui` opens the web interface in your browser, on localhost, with an access token. Use `-addr localhost:9090 -no-spawn` on a headless box and tunnel the port over SSH. Do not use `-no-auth` or `-cors` on anything reachable from a network.
- `mount` needs FUSE (`fuse3` on Linux, macFUSE on macOS). Unmount with `umount ~/mnt` (`fusermount -u` on some Linux setups).
