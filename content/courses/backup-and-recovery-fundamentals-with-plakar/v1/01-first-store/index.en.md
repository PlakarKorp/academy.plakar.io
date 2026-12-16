---
aliases: ["/courses/protect-data-with-plakar/v1/01-first-store/"]
title: "Install Plakar and create a store"
layout: "lesson"
weight: 2
summary: "A working `plakar` binary and an encrypted, empty Kloset store in the lab."
duration_minutes: 40
lab: "container"
concepts: ["repository", "encryption-at-rest", "deduplication"]
objectives: ["Install Plakar on your system", "Create an encrypted Kloset store", "Explain why a backup store is encrypted by default"]
why: "A backup is only as safe as the place it is kept. Backups usually end up on storage you trust less than the original: a cloud bucket, a NAS, an external disk. Encrypting the store means a stolen disk or a leaky bucket reveals nothing. Plakar encrypts by default, so the safe choice is the easy one."
expected_outcome: "`plakar version` prints v1.1.8 or later, and `plakar at $S ls` runs without error and lists no snapshots."
check: [{"q": "You lose the passphrase of an encrypted store. What can you recover?", "options": ["Everything, with `plakar create -reset`", "Nothing: the data cannot be decrypted", "Only the file names", "Everything, by asking the Plakar team"], "answer": 1, "explain": "Plakar does not keep a copy of your key. Without the passphrase the data cannot be decrypted, by you or by anyone else."}, {"q": "Without `at`, which store does a `plakar` command use?", "options": ["The current directory", "`~/.plakar`", "`/var/backups`", "None: it fails"], "answer": 1, "explain": "`~/.plakar` is the default store. This course always passes `at` so you never touch it by accident."}, {"q": "Why can two files with different names share storage in a store?", "options": ["Plakar compresses names", "Chunks are addressed by the hash of their content", "Plakar keeps only the newest file", "They cannot"], "answer": 1, "explain": "Chunks are named by their content. Identical content gives identical chunks, whatever the file is called."}]
troubleshoot: ["`plakar: command not found`: the binary is not on your `PATH`. Open a new shell, or check with `which plakar`.", "Exit status 77 on `ls`: wrong passphrase, or `PLAKAR_PASSPHRASE` is not exported in this shell.", "macOS refuses to run the binary: approve it in System Settings, Privacy & Security."]
---

## Concepts

| Term | What it is |
| --- | --- |
| Kloset store | The repository that holds your backups. A directory, a bucket, an SFTP path, a `.ptar` file… Encrypted by default. |
| Snapshot | One immutable backup run. Identified by an ID; carries metadata (tags, name, job…). |
| Chunk | Data is cut into content-defined chunks, addressed by their hash. A chunk already in the store is never written twice: that is deduplication. |
| Source (importer) | Where data comes from: the local filesystem by default, or S3, SFTP, a database… through integrations. |
| Destination (exporter) | Where a restore writes to: a local directory by default, or a remote target. |

Every command takes the form `plakar [at <store>] <subcommand> …`. Without `at`, Plakar uses `~/.plakar`. In this course we always pass `at $S`.

## Install

| Platform | Command |
| --- | --- |
| macOS | `brew install plakarkorp/tap/plakar` (then approve the binary in System Settings → Privacy & Security) |
| Debian / Ubuntu | Add the APT repository, then `sudo apt-get install plakar` (full steps below) |
| Fedora / RPM | Add `/etc/yum.repos.d/plakar.repo`, then `sudo dnf install plakar` |
| Arch | `yay -S plakar` |
| Any, with Go ≥ 1.26.10 | `go install github.com/PlakarKorp/plakar@v1.1.8` |
| Windows / others | Binary from plakar.io/download, placed on your `PATH` |

Debian / Ubuntu in full:

```sh
$ sudo apt-get install -y curl gnupg2
$ curl -fsSL https://plakar.io/dist/keys/plakar-packages.gpg | sudo gpg --dearmor -o /usr/share/keyrings/plakar.gpg
$ echo "deb [signed-by=/usr/share/keyrings/plakar.gpg] https://plakar.io/dist/repos/deb/ stable main" | sudo tee /etc/apt/sources.list.d/plakar.list
$ sudo apt-get update && sudo apt-get install plakar
```

Check it:

```sh
$ plakar version
```

## Set up the lab

Everything happens in a throwaway lab directory so you never touch `~/.plakar` or real data:

```sh
$ mkdir -p ~/plakar-lab && cd ~/plakar-lab
$ export S=~/plakar-lab/store          # the Kloset store we will create
$ export PLAKAR_PASSPHRASE='lab-only-passphrase'   # lab only; Module 7 replaces this
```

Create a small dataset with text, binaries and a nested tree:

```sh
$ mkdir -p data/docs data/src data/media data/tmp
$ for i in $(seq 1 20); do echo "note $i: $(date)" > data/docs/note$i.md; done
$ printf 'package main\n\nfunc main() {}\n' > data/src/main.go
$ head -c $((20*1024*1024)) /dev/urandom > data/media/blob.bin
$ echo scratch > data/tmp/cache.tmp
```

To reset the lab at any point: `rm -rf ~/plakar-lab` and run the setup again.

## Create a store

```sh
$ plakar at $S create
```

Because `PLAKAR_PASSPHRASE` is set, Plakar does not prompt. Without it, `create` asks for the passphrase twice. Lose the passphrase and the data is gone: there is no recovery.

An unencrypted store needs `create -plaintext`, and every later command on it refuses to run unless `PLAKAR_INSECURE_PLAINTEXT` is set. Avoid it outside tests.
