---
aliases: ["/courses/protect-data-with-plakar/v1/06-names-and-secrets/"]
title: "Named stores, sources and passphrases"
layout: "lesson"
weight: 6
summary: "Replace paths and an exported passphrase with short `@names`, and get the passphrase out of your shell environment."
duration_minutes: 40
lab: "container"
concepts: ["secrets-management", "configuration"]
objectives: ["Name stores, sources and destinations", "Provide the passphrase without exposing it", "Share configuration without sharing secrets"]
why: "An encrypted store moves the problem to the key. A passphrase typed into an environment variable ends up in shell history and child processes; one lost forever takes the data with it. Real setups fetch the key from a secret manager at run time, and that secret manager has its own backup."
expected_outcome: "`plakar at @lab ls` runs with `PLAKAR_PASSPHRASE` unset and without prompting."
check: [{"q": "Which passphrase source wins when several are set?", "options": ["`PLAKAR_PASSPHRASE`", "The `-keyfile` flag", "The prompt", "`passphrase_cmd`"], "answer": 1, "explain": "A key file passed on the command line comes first, then the store configuration, then the environment."}, {"q": "Where are named stores saved?", "options": ["Inside the store", "`~/.config/plakar/stores.yml`", "`/etc/plakar.conf`", "In the shell history"], "answer": 1, "explain": "Stores, sources and destinations each have their own YAML file under `~/.config/plakar/`."}, {"q": "What does `passphrase_cmd` give you over `passphrase=`?", "options": ["Nothing", "The secret is fetched at run time and never written in the configuration", "Stronger encryption", "It works without a passphrase"], "answer": 1, "explain": "The configuration holds a command, not the secret, so it can be shared and committed."}]
troubleshoot: ["`could not resolve repository: @lab`: the store is not defined. Check with `plakar store show`.", "Still prompted: run the `passphrase_cmd` command on its own and check it prints only the passphrase."]
---

Three commands manage named configurations, saved under `~/.config/plakar/`:

| Command | Names a… | Used as | File |
| --- | --- | --- | --- |
| `plakar store` | Kloset store | `plakar at @name …` | `stores.yml` |
| `plakar source` | place to back up | `backup @name` | `sources.yml` |
| `plakar destination` | place to restore to | `restore -to @name …` | `destinations.yml` |

All three share the same subcommands: `add`, `set`, `unset`, `show [-secrets]`, `check`, `ping`, `rm`, `import`.

## Name the lab store

```sh
$ plakar store add lab fs://$S
$ plakar store show
$ plakar at @lab ls
```

## Passphrases, in order of precedence

| Method | How | Trade-off |
| --- | --- | --- |
| Key file | `plakar -keyfile ~/.config/plakar/lab.key at @lab …` | Explicit per command |
| In store config | `plakar store set lab passphrase=…` | Plaintext in `stores.yml` |
| From a command | `plakar store set lab passphrase_cmd='pass show plakar/lab'` | Pulls from a secret manager at run time; recommended |
| Environment | `PLAKAR_PASSPHRASE` | Leaks into shell history and child processes |
| Prompt | none of the above | Interactive only |

`passphrase_cmd` runs any command and reads the passphrase from its output: `pass`, `security find-generic-password -w` on macOS, `op read` for 1Password, or `cat` of a mode-600 file.

## Sources and destinations

```sh
$ plakar source add labdata fs://$HOME/plakar-lab/data
$ plakar at @lab backup @labdata                 # whole source
$ plakar at @lab backup @labdata:docs            # relative: appended to the source path
$ plakar destination add drill fs:///tmp/drill
$ plakar at @lab restore -to @drill <id>
```

For remote connectors, options go in the config as `option=value` and can be overridden per run with `-o option=value`. `show` hides secrets unless you pass `-secrets`.
