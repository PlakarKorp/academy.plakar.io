---
aliases: ["/courses/protect-data-with-plakar/v1/10-integrations/"]
title: "Integrations"
layout: "lesson"
weight: 11
summary: "Install connectors so Plakar can store to, back up from, and restore to more than the local filesystem."
duration_minutes: 40
lab: "vm"
concepts: ["connectors", "least-privilege"]
objectives: ["Install integration packages", "Use a remote store and a remote source", "Plan protection for a system you run"]
why: "Most data does not live on a laptop: it sits in buckets, databases and SaaS tools. A protection plan covers those sources and puts a copy somewhere else. Connectors hold credentials, so each one gets only the access it needs."
expected_outcome: "The `sftp` package is installed and a loopback SFTP store holds a synced copy of the lab store."
check: [{"q": "Which three kinds of connectors can an integration provide?", "options": ["Input, output, cache", "Storage, importer, exporter", "Client, server, proxy", "Read, write, delete"], "answer": 1, "explain": "Storage holds a store, an importer is a backup source, an exporter a restore destination."}, {"q": "Which connectors ship with Plakar v1.1.8 without installing a package?", "options": ["s3 and sftp", "fs, http, ptar, tar and stdio", "Only fs", "All of them"], "answer": 1, "explain": "Everything else, S3 and SFTP included, is installed with `plakar pkg add`."}, {"q": "How do you test a new store's credentials before the first real run?", "options": ["Run a backup and see", "`plakar store ping <name>`", "`plakar check`", "`plakar login`"], "answer": 1, "explain": "`ping` checks connectivity and credentials without writing anything."}]
troubleshoot: ["`pkg add` asks you to log in: run `plakar login`, or build the package locally with `plakar pkg build ./<recipe>.yaml`.", "SFTP authentication fails: make sure `ssh` to the same host works with your key first."]
---

Every integration provides up to three connectors: a **storage** (where a Kloset store lives), an **importer** (a backup source) and an **exporter** (a restore destination). Once installed, they are used through the same `store`, `source` and `destination` commands as Module 7.

| Family | Examples |
| --- | --- |
| Storage and cloud | s3, sftp, gcs, azblob, webdav, smb, nfs, dropbox, googledrive, onedrive, rclone |
| Infrastructure | proxmox, kubernetes, etcd, vmware, vault |
| Databases | postgres, mysql, mongodb, mssql, sqlite |
| Other | imap, notion, ldap, vss |

The full catalog and each connector's options are at plakar.io/docs → Integrations.

## Install packages

Prebuilt packages come from the Plakar package server, which needs a free login:

```sh
$ plakar login                  # GitHub OAuth in the browser (default)
$ plakar login -email you@example.com
$ plakar pkg add sftp           # latest; sftp@<version> pins one
$ plakar pkg show               # installed packages
$ plakar pkg add -u             # update all installed packages
$ plakar pkg rm sftp
```

No login wanted: `plakar pkg build ./<recipe>.yaml` fetches the sources named in the integration's recipe (see `plakar-pkg-recipe.yaml(5)`) and builds the package in the current directory (needs `git`, `make` and a Go toolchain). Packages are signature-checked and your own build is not signed, so install it with `plakar pkg add -allow-unsigned ./<file>.ptar`. Use `-allow-unsigned` for your own builds only.

## Use one

```sh
$ plakar store add nas sftp://backup@nas.local/srv/plakar passphrase_cmd="pass show plakar/nas"
$ plakar at @nas create
$ plakar at @lab sync to @nas

$ plakar source add web sftp://deploy@web1/var/www
$ plakar at @lab backup -tag web @web
```

Use `plakar source ping web` or `plakar store ping nas` to test connectivity and credentials before the first real run.
