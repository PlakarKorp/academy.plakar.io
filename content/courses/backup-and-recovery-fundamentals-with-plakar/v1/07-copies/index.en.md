---
aliases: ["/courses/protect-data-with-plakar/v1/07-copies/"]
title: "More than one copy"
layout: "lesson"
weight: 8
summary: "Keep independent copies in separate stores, serve a store over the network, and pack a store into one portable file."
duration_minutes: 50
lab: "container"
concepts: ["3-2-1-rule", "failure-domains", "ransomware-resilience"]
objectives: ["Keep independent copies in separate stores", "Serve a store over the network safely", "Pack a store into a portable archive"]
why: "One store is one failure domain: one disk, one bucket, one set of credentials. Ransomware goes after every backup it can reach. The 3-2-1 rule (three copies, two media, one off-site) and copies that a client cannot delete are what survive a bad day."
expected_outcome: "Both stores list the same snapshot IDs, and a note restored from the portable archive matches the original."
check: [{"q": "What does 3-2-1 stand for?", "options": ["3 backups a day, 2 checks, 1 restore", "3 copies, 2 kinds of media, 1 off-site", "3 stores, 2 keys, 1 admin", "3 weeks, 2 months, 1 year"], "answer": 1, "explain": "Three copies of the data, on two kinds of media, with one off-site."}, {"q": "You run `sync to` twice with no new snapshot in between. What does the second run transfer?", "options": ["Everything again", "Nothing", "Only metadata", "The newest snapshot"], "answer": 1, "explain": "Sync copies what the target lacks. That makes it safe to schedule."}, {"q": "A client uses a store through `plakar server` started without `-allow-delete`. Can it remove snapshots?", "options": ["No, every delete is refused", "Yes: `rm` and `prune` still work; only physical deletion of stored data is refused", "Only with the passphrase of the server", "Only after `maintenance`"], "answer": 1, "explain": "`-allow-delete` controls physical deletion, such as reclaiming space. Removing a snapshot is a write the server accepts. A copy a compromised client cannot erase has to be out of its reach."}]
troubleshoot: ["Sync asks for a passphrase: the other store needs its own `passphrase_cmd`.", "HTTP store refuses access: check that `auth_token` matches the server's `-token`.", "Token over plain HTTP refused: add `insecure=true` in the lab only; use HTTPS elsewhere."]
---

One store is one failure domain: a disk, a bucket, a credential. The usual rule is 3-2-1: three copies, on two kinds of media, one off-site. Plakar gets you there with `sync`, which copies snapshots between stores; each store keeps its own encryption key.

## Sync

```sh
$ plakar at @lab sync to @lab2              # push everything missing in lab2
$ plakar at @lab sync <id> to @lab2         # one snapshot
$ plakar at @lab sync -since 7d with @lab2  # both directions, last week only
$ plakar at @lab2 sync from @lab            # pull, run from the other side
```

`sync` accepts the query flags of Module 5, and transfers only chunks the target lacks.

## Serve a store over HTTP

`plakar server` exposes a store; clients use it as an `http://` or `https://` store.

```sh
# on the backup host
$ plakar at @lab2 server -listen 127.0.0.1:9876 -token s3cret

# on the client
$ plakar store add remote http://127.0.0.1:9876 auth_token=s3cret insecure=true \
    passphrase_cmd="cat $HOME/.config/plakar/lab2.key"
$ plakar at @remote ls
```

The server only moves encrypted data; the passphrase stays on the client. Without `-allow-delete` it refuses to physically delete stored data, so `maintenance` cannot reclaim space through it, but a client can still remove snapshots with `rm` or `prune`. A copy that a compromised client cannot erase must be out of its reach: pulled by the backup host with `sync from`, or kept offline as a `.ptar`. Off localhost, use `-cert` and `-key` for HTTPS; `insecure=true` is only for sending a token over plain HTTP in a lab.

## Remote storage

v1.1.8 ships with the `fs`, `http`, `ptar`, `tar` and `stdio` connectors. S3, SFTP, and the rest are packages you install (Module 11), then use the same way:

```sh
$ plakar store add offsite s3://s3.eu-west-3.amazonaws.com/my-backups \
    access_key=… secret_access_key=… passphrase_cmd="pass show plakar/offsite"
$ plakar at @offsite create
$ plakar at @lab sync to @offsite
```

## Portable archives: ptar

A `.ptar` file is a complete, encrypted Kloset store in one file. Good for cold storage, removable media, or handing a backup to someone. It has its own passphrase: `ptar` asks for the source store's passphrase (it does not run `passphrase_cmd`), then twice for the new archive's, which is the one you give to open it later.

```sh
$ plakar ptar -o ~/plakar-lab/lab.ptar -k @lab               # bundle an existing store
$ plakar ptar -o ~/plakar-lab/docs.ptar ~/plakar-lab/data/docs # back up paths straight into one
$ plakar at ptar://$HOME/plakar-lab/lab.ptar ls
```
