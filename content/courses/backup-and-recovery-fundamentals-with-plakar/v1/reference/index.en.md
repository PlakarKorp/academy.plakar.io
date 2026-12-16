---
aliases: ["/courses/protect-data-with-plakar/v1/reference/"]
title: "Cheat sheet"
layout: "lesson"
weight: 99
kind: "reference"
summary: "Commands, exit codes and environment variables on one page."
---

| Task | Command |
| --- | --- |
| Create a store | `plakar at <store> create` |
| Back up | `plakar at @s backup [-check] [-tag t] [-ignore-file f] <path or @source>` |
| List snapshots / content | `plakar at @s ls` · `plakar at @s ls -recursive <id>:/path` |
| Snapshot details and read errors | `plakar at @s info <id>` · `info -errors <id>` |
| Restore | `plakar at @s restore -to <dir or @dest> <id>[:/path]` |
| Print a file | `plakar at @s cat <id>:/path` |
| Export as tar.gz / zip | `plakar at @s archive -format tarball\|zip -output f <id>:/path` |
| Browse | `plakar at @s ui` · `plakar at @s mount -to ~/mnt` |
| Find / compare | `plakar at @s locate 'pattern'` · `plakar at @s diff <id1> <id2>` |
| Verify | `plakar at @s check` · `check -fast -latest` |
| Copy to another store | `plakar at @s sync to @other` |
| Delete | `plakar at @s rm -apply <id>` |
| Apply retention | `plakar at @s prune -policy p -apply` |
| Reclaim space | `plakar at @s maintenance` |
| Named configs | `plakar store\|source\|destination add\|set\|show\|ping\|rm …` |
| Policies | `plakar policy add\|set\|show\|rm …` |
| Integrations | `plakar login` · `plakar pkg add\|show\|rm <name>` |
| Single-file archive | `plakar ptar -o f.ptar -k @s` · `plakar at ptar://f.ptar ls` |
| Serve a store | `plakar at @s server -listen host:port -token t` |
| Help | `plakar help` · `plakar help <command>` · `plakar help query` |

## Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Success |
| 1 | General error, including a missing key file or a failing `passphrase_cmd` |
| 2 | Invalid flag (usage is printed) |
| 65 | Data integrity check failed |
| 66 | Store could not be opened or found |
| 77 | Wrong passphrase, or plaintext store without `PLAKAR_INSECURE_PLAINTEXT` |
| 78 | Incompatible store version |

## Environment and files

| Name | Role |
| --- | --- |
| `PLAKAR_PASSPHRASE` | Store passphrase (overridden by `-keyfile` and by store config) |
| `PLAKAR_REPOSITORY` | Default store instead of `~/.plakar` |
| `PLAKAR_TAGS` | Default tags for `backup` |
| `PLAKAR_INSECURE_PLAINTEXT` | Opt-in to unencrypted stores |
| `~/.config/plakar/{stores,sources,destinations}.yml` | Named configurations |
| `~/.cache/plakar` | Local cache; safe to delete, rebuilt on demand |
