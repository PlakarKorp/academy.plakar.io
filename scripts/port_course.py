#!/usr/bin/env python3
"""One-off import of the flagship course from its Markdown export.

Writes lesson bundles under content/ and instructor solutions under a
separate tree that is never mounted into the site.
"""
import json
import re
import sys
from pathlib import Path

SRC = Path(sys.argv[1])
SITE = Path(sys.argv[2])
INSTR = Path(sys.argv[3])

COURSE = "protect-data-with-plakar"
VERSION = "v1"

LESSONS = [
    dict(n=1, slug="01-first-store", title="Install Plakar and create a store", minutes=40, lab="container",
         concepts=["repository", "encryption-at-rest", "deduplication"],
         objectives=["Install Plakar on your system", "Create an encrypted Kloset store", "Explain why a backup store is encrypted by default"],
         why="A backup is only as safe as the place it is kept. Backups usually end up on storage you trust less than the original: a cloud bucket, a NAS, an external disk. Encrypting the store means a stolen disk or a leaky bucket reveals nothing. Plakar encrypts by default, so the safe choice is the easy one.",
         outcome="`plakar version` prints v1.1.8 or later, and `plakar at $S ls` runs without error and lists no snapshots.",
         check=[
             dict(q="You lose the passphrase of an encrypted store. What can you recover?", options=["Everything, with `plakar create -reset`", "Nothing: the data cannot be decrypted", "Only the file names", "Everything, by asking the Plakar team"], answer=1, explain="Plakar does not keep a copy of your key. Without the passphrase the data cannot be decrypted, by you or by anyone else."),
             dict(q="Without `at`, which store does a `plakar` command use?", options=["The current directory", "`~/.plakar`", "`/var/backups`", "None: it fails"], answer=1, explain="`~/.plakar` is the default store. This course always passes `at` so you never touch it by accident."),
             dict(q="Why can two files with different names share storage in a store?", options=["Plakar compresses names", "Chunks are addressed by the hash of their content", "Plakar keeps only the newest file", "They cannot"], answer=1, explain="Chunks are named by their content. Identical content gives identical chunks, whatever the file is called."),
         ],
         troubleshoot=["`plakar: command not found`: the binary is not on your `PATH`. Open a new shell, or check with `which plakar`.", "Exit status 77 on `ls`: wrong passphrase, or `PLAKAR_PASSPHRASE` is not exported in this shell.", "macOS refuses to run the binary: approve it in System Settings, Privacy & Security."]),
    dict(n=2, slug="02-first-backup", title="Your first backup", minutes=30, lab="container",
         concepts=["snapshot", "recovery-point-objective", "content-defined-chunking"],
         objectives=["Take, list and inspect snapshots", "Measure deduplication on repeated backups", "Find files a backup could not read"],
         why="A snapshot is a point in time you can return to. How often you take them decides how much work you can lose: the recovery point objective (RPO). Deduplication is what makes frequent snapshots affordable, because unchanged data is never stored twice.",
         outcome="`plakar at $S ls` lists at least three snapshots, and the store grew far less than three times the size of the dataset.",
         check=[
             dict(q="You back up an unchanged directory a second time. What does the store gain?", options=["A full second copy", "Almost nothing: only the snapshot's metadata", "Half a copy", "Nothing at all, the backup is refused"], answer=1, explain="Every chunk is already in the store, so only metadata describing the new snapshot is written."),
             dict(q="Where do you find files that could not be read during a backup?", options=["`plakar check`", "`plakar info -errors <id>`", "`plakar ls -recursive`", "Nowhere, the backup fails"], answer=1, explain="The backup completes and records what it skipped. `info -errors` lists those files."),
             dict(q="One byte is inserted at the start of a 20 MB file. What does the next backup store?", options=["The whole file again", "Only the chunks around the change", "Nothing", "A diff file"], answer=1, explain="Chunk boundaries follow the content, so they realign after the insertion. Fixed-size blocks would all shift."),
         ],
         troubleshoot=["`ls <id>:path` shows nothing: paths in a snapshot are absolute. Use `$HOME/...`, not `~/...` inside the quotes.", "Permission errors during backup: check them with `info -errors`, and run the backup as a user who can read the files."]),
    dict(n=3, slug="03-restore", title="Getting data back", minutes=40, lab="container",
         concepts=["recovery-time-objective", "restore-drill"],
         objectives=["Restore a snapshot, a directory or a single file", "Export data as an archive", "Prove a restore is identical to the original"],
         why="Nobody needs backups; everybody needs restores. The time a restore takes is the recovery time objective (RTO), and a backup that was never restored is a hypothesis. Regular restore drills are how teams find out, in advance, that something is missing.",
         outcome="A deleted note is restored byte-identical, and a full restore to `/tmp/drill` matches the live tree with `diff -r`.",
         check=[
             dict(q="Why always pass `-to` to `restore`?", options=["It is faster", "Without it, files are written into the current directory", "It encrypts the output", "It is required by the command"], answer=1, explain="Without `-to`, `restore` writes where you stand, which can overwrite the very data you are protecting."),
             dict(q="A colleague needs a few files as a single attachment. Which command?", options=["`plakar restore`", "`plakar archive -format zip`", "`plakar cat`", "`plakar sync`"], answer=1, explain="`archive` produces a tarball or zip of any path in a snapshot."),
             dict(q="When has a restore drill succeeded?", options=["When `restore` exits 0", "When files appear in the target", "When the restored tree is identical to the source, for example `diff -r` prints nothing", "When the store is smaller"], answer=2, explain="Only a comparison proves the content is right. An exit status says the command ran."),
         ],
         troubleshoot=["Restore fails on file ownership as a non-root user: add `-skip-permissions`.", "`mount` fails: install FUSE (`fuse3` on Linux, macFUSE on macOS), or browse with `plakar ui` instead.", "`ui` on a remote machine: run it with `-addr localhost:9090 -no-spawn` and open an SSH tunnel to that port."]),
    dict(n=4, slug="04-label-find-exclude", title="Label, find, compare, exclude", minutes=40, lab="container",
         concepts=["metadata", "selection", "exclusion"],
         objectives=["Attach metadata to snapshots and query it", "Find files across history and compare snapshots", "Exclude files safely and verify the rules"],
         why="During an incident, finding the right snapshot quickly is part of recovery time. Labels such as job and tag also drive retention later. Exclusions keep caches and temporary files out, but a wrong rule silently drops data from every future backup, so rules are always checked before use.",
         outcome="`ls -tag daily` shows exactly the daily snapshots, and a dry run with your ignore file lists no `tmp/` entry and no `.bin` file.",
         check=[
             dict(q="What does `-days 7 -per-day 1` select?", options=["Everything from the last 7 days plus one per day forever", "At most one snapshot per day over the last 7 days", "Exactly seven snapshots", "The newest snapshot only"], answer=1, explain="Within one time unit, the window and the per-bucket cap form a single rule."),
             dict(q="How do you list every snapshot except those tagged `daily`?", options=["`ls -tag -daily`", "`ls -tag '!daily'`", "`ls -exclude daily`", "`ls -not daily`"], answer=1, explain="A `!` prefix negates a tag. Quote it so your shell leaves it alone."),
             dict(q="Why run `backup -dry-run` after changing ignore rules?", options=["It makes the next backup faster", "A wrong rule silently removes data from every future snapshot", "It is required by Plakar", "It cleans the cache"], answer=1, explain="Nothing warns you about data you excluded. The dry run is the only place you see it."),
         ],
         troubleshoot=["`locate` finds nothing: quote the pattern, otherwise your shell expands it first.", "An ignore rule has no effect: rules use gitignore syntax; directories need a trailing slash."]),
    dict(n=5, slug="05-integrity", title="Verify integrity", minutes=30, lab="container",
         concepts=["integrity", "bit-rot", "tamper-evidence"],
         objectives=["Verify a store fully and quickly", "Recognise how corruption is reported", "Explain why independent copies are needed"],
         why="Disks fail quietly, files rot, and attackers tamper. Without verification, damage is discovered on the day of the restore, which is the worst day to find out. Plakar authenticates every chunk, so damage is detectable; checking regularly turns detectable into detected.",
         outcome="A full `check` exits 0 on the lab store and fails with a non-zero status on the damaged copy.",
         check=[
             dict(q="What does `check -fast` skip?", options=["Nothing, it is just optimised", "Reading and authenticating the data itself", "Snapshot metadata", "Encryption"], answer=1, explain="`-fast` verifies structure only. Damage inside a data chunk can pass unnoticed."),
             dict(q="Which exit status reports corrupted data?", options=["1", "65", "66", "77"], answer=1, explain="65 is a data integrity failure. 77 is a passphrase or key problem, 66 a store that cannot be opened."),
             dict(q="Why can one damaged chunk affect several snapshots?", options=["Snapshots are copies of each other", "Deduplication shares chunks between snapshots", "Checks are global", "It cannot"], answer=1, explain="A chunk stored once is referenced by every snapshot that contains it."),
         ],
         troubleshoot=["A full check takes long: it reads all stored data. Use `-fast` or `backup -check` daily and a full check weekly.", "The damaged copy still passes: the bytes you overwrote may not be in a referenced chunk. Pick another file or offset."]),
    dict(n=6, slug="06-names-and-secrets", title="Named stores, sources and passphrases", minutes=40, lab="container",
         concepts=["secrets-management", "configuration"],
         objectives=["Name stores, sources and destinations", "Provide the passphrase without exposing it", "Share configuration without sharing secrets"],
         why="An encrypted store moves the problem to the key. A passphrase typed into an environment variable ends up in shell history and child processes; one lost forever takes the data with it. Real setups fetch the key from a secret manager at run time, and that secret manager has its own backup.",
         outcome="`plakar at @lab ls` runs with `PLAKAR_PASSPHRASE` unset and without prompting.",
         check=[
             dict(q="Which passphrase source wins when several are set?", options=["`PLAKAR_PASSPHRASE`", "The `-keyfile` flag", "The prompt", "`passphrase_cmd`"], answer=1, explain="A key file passed on the command line comes first, then the store configuration, then the environment."),
             dict(q="Where are named stores saved?", options=["Inside the store", "`~/.config/plakar/stores.yml`", "`/etc/plakar.conf`", "In the shell history"], answer=1, explain="Stores, sources and destinations each have their own YAML file under `~/.config/plakar/`."),
             dict(q="What does `passphrase_cmd` give you over `passphrase=`?", options=["Nothing", "The secret is fetched at run time and never written in the configuration", "Stronger encryption", "It works without a passphrase"], answer=1, explain="The configuration holds a command, not the secret, so it can be shared and committed."),
         ],
         troubleshoot=["`could not resolve repository: @lab`: the store is not defined. Check with `plakar store show`.", "Still prompted: run the `passphrase_cmd` command on its own and check it prints only the passphrase."]),
    dict(n=7, slug="07-copies", title="More than one copy", minutes=50, lab="container",
         concepts=["3-2-1-rule", "failure-domains", "ransomware-resilience"],
         objectives=["Keep independent copies in separate stores", "Serve a store over the network safely", "Pack a store into a portable archive"],
         why="One store is one failure domain: one disk, one bucket, one set of credentials. Ransomware goes after every backup it can reach. The 3-2-1 rule (three copies, two media, one off-site) and copies that a client cannot delete are what survive a bad day.",
         outcome="Both stores list the same snapshot IDs, and a note restored from the portable archive matches the original.",
         check=[
             dict(q="What does 3-2-1 stand for?", options=["3 backups a day, 2 checks, 1 restore", "3 copies, 2 kinds of media, 1 off-site", "3 stores, 2 keys, 1 admin", "3 weeks, 2 months, 1 year"], answer=1, explain="Three copies of the data, on two kinds of media, with one off-site."),
             dict(q="You run `sync to` twice with no new snapshot in between. What does the second run transfer?", options=["Everything again", "Nothing", "Only metadata", "The newest snapshot"], answer=1, explain="Sync copies what the target lacks. That makes it safe to schedule."),
             dict(q="Why does `plakar server` refuse deletes by default?", options=["Deletes are slow", "So a compromised client cannot erase the history", "HTTP cannot delete", "It saves disk space"], answer=1, explain="A backup server that obeys any delete is one stolen credential away from empty."),
         ],
         troubleshoot=["Sync asks for a passphrase: the other store needs its own `passphrase_cmd`.", "HTTP store refuses access: check that `auth_token` matches the server's `-token`.", "Token over plain HTTP refused: add `insecure=true` in the lab only; use HTTPS elsewhere."]),
    dict(n=8, slug="08-retention", title="Retention: delete, prune, reclaim", minutes=40, lab="container",
         concepts=["retention-policy", "data-minimisation"],
         objectives=["Delete snapshots safely", "Write and apply a retention policy", "Reclaim storage space"],
         why="Keeping everything forever costs money and can break the law: personal data often has a maximum retention period. Keeping too little leaves you without the version you need. A retention policy is that trade-off written down, and since deletion cannot be undone, it is always previewed first.",
         outcome="The dry-run plan matches your policy, and after `-apply` and `maintenance` only the kept snapshots remain.",
         check=[
             dict(q="After `rm -apply`, when is disk space actually freed?", options=["Immediately", "When `maintenance` runs", "At the next backup", "Never"], answer=1, explain="`rm` and `prune` remove snapshots; `maintenance` reclaims chunks no snapshot uses any more."),
             dict(q="What does a retention policy describe?", options=["What to delete", "What to keep", "When to back up", "Where to store"], answer=1, explain="The policy selects the snapshots to keep; `prune` deletes the rest."),
             dict(q="You prune the primary, then run `sync with` the secondary. What happens?", options=["Both are pruned", "The pruned snapshots come back from the secondary", "Nothing", "The secondary is deleted"], answer=1, explain="`sync with` copies missing snapshots in both directions. Use one-way `sync to` and prune each store on its own."),
         ],
         troubleshoot=["`prune` deletes nothing: without `-apply` it only shows the plan.", "`date -d` fails on macOS: use `date -v-${d}d -Iseconds`.", "`maintenance` frees little: the chunks are still used by other snapshots."]),
    dict(n=9, slug="09-scheduling", title="Schedule it", minutes=40, lab="vm",
         concepts=["automation", "monitoring"],
         objectives=["Write a backup job script", "Schedule it with systemd or cron", "Make failures visible"],
         why="Backups that depend on someone remembering stop happening. A schedule makes them routine; reporting failures makes sure someone notices when routine breaks. A timer that catches up after downtime covers the laptop that was closed at 2 a.m.",
         outcome="Two scheduled runs appear in the journal, and each adds a `nightly` snapshot to both stores.",
         check=[
             dict(q="What does `Persistent=true` do in a systemd timer?", options=["Keeps the service running", "Runs a missed job at the next start", "Stores logs forever", "Retries on failure"], answer=1, explain="If the machine was off at the scheduled time, the job runs once it is back."),
             dict(q="Why start the job script with `set -e`?", options=["For speed", "The first failure stops the script and its exit status reaches the scheduler", "It enables encryption", "It hides errors"], answer=1, explain="Without it, a failed backup followed by a successful command reports success."),
             dict(q="Why is the full check in a weekly job, not the nightly one?", options=["It needs root", "It reads all data and is slow; daily is not needed", "It cannot run at night", "It deletes snapshots"], answer=1, explain="Expensive verification and maintenance run weekly; the nightly job stays short."),
         ],
         troubleshoot=["The user timer does not run while you are logged out: `loginctl enable-linger $USER`.", "`plakar` not found inside the unit: systemd uses a minimal `PATH`; use the absolute path.", "The job waits for a passphrase: the store needs `passphrase_cmd` (lesson 6)."]),
    dict(n=10, slug="10-integrations", title="Integrations", minutes=40, lab="vm",
         concepts=["connectors", "least-privilege"],
         objectives=["Install integration packages", "Use a remote store and a remote source", "Plan protection for a system you run"],
         why="Most data does not live on a laptop: it sits in buckets, databases and SaaS tools. A protection plan covers those sources and puts a copy somewhere else. Connectors hold credentials, so each one gets only the access it needs.",
         outcome="The `sftp` package is installed and a loopback SFTP store holds a synced copy of the lab store.",
         check=[
             dict(q="Which three kinds of connectors can an integration provide?", options=["Input, output, cache", "Storage, importer, exporter", "Client, server, proxy", "Read, write, delete"], answer=1, explain="Storage holds a store, an importer is a backup source, an exporter a restore destination."),
             dict(q="Which connectors ship with Plakar v1.1.8 without installing a package?", options=["s3 and sftp", "fs, http, ptar, tar and stdio", "Only fs", "All of them"], answer=1, explain="Everything else, S3 and SFTP included, is installed with `plakar pkg add`."),
             dict(q="How do you test a new store's credentials before the first real run?", options=["Run a backup and see", "`plakar store ping <name>`", "`plakar check`", "`plakar login`"], answer=1, explain="`ping` checks connectivity and credentials without writing anything."),
         ],
         troubleshoot=["`pkg add` asks you to log in: run `plakar login`, or build the package locally with `plakar pkg build <recipe.yaml>`.", "SFTP authentication fails: make sure `ssh` to the same host works with your key first."]),
    dict(n=11, slug="11-capstone", title="Capstone: back up a real machine", minutes=120, lab="vm",
         summary="Design a setup you would trust with a real machine, then prove it by recovering from a simulated loss.",
         concepts=["backup-architecture", "disaster-recovery"],
         objectives=["Design and run a complete backup setup", "Recover from a simulated loss", "Measure recovery time and document it"],
         why="Each lesson covered one piece. A real setup needs all of them at once, and only a recovery drill shows whether they fit together. The number you leave with, how long a full recovery takes, is one most organisations do not know.",
         outcome="A one-page runbook and a measured recovery time from the off-site copy alone.",
         check=[],
         troubleshoot=[]),
]

GOAL_RE = re.compile(r"^Goal: (.*)$")


def split_sections(text):
    parts = re.split(r"^## ", text, flags=re.M)
    out = {}
    for p in parts[1:]:
        head, _, body = p.partition("\n")
        out[head.strip()] = body
    return out


def demote(md):
    # ### -> ## inside a lesson, the lesson title is the page h1
    return re.sub(r"^### ", "## ", md, flags=re.M)


def parse_exercises(block):
    items = []
    cur = None
    mode = None
    for line in block.splitlines():
        m = re.match(r"^(\d+)\. (.*)$", line)
        if m:
            cur = dict(prompt=[m.group(2)], solution=[])
            items.append(cur)
            mode = "prompt"
            continue
        if cur is None:
            continue
        if re.match(r"^   - Solution\s*$", line):
            mode = "solution"
            continue
        if mode == "prompt":
            cur["prompt"].append(line[3:] if line.startswith("   ") else line)
        else:
            cur["solution"].append(line[5:] if line.startswith("     ") else line.strip())
    out = []
    for it in items:
        first = it["prompt"][0]
        stars = len(re.match(r"^(★*)", first).group(1))
        it["prompt"][0] = first[stars:].lstrip()
        out.append(dict(level=stars, prompt="\n".join(it["prompt"]).strip(), solution="\n".join(it["solution"]).strip()))
    return out


def fm(d):
    return "---\n" + json_yaml(d) + "---\n"


def json_yaml(d):
    # JSON is valid YAML; keeps quoting unambiguous for translators' tools.
    lines = []
    for k, v in d.items():
        lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    return "\n".join(lines) + "\n"


def main():
    text = SRC.read_text()
    secs = split_sections(text)
    about = secs["About this course"]
    about_main, _, lab = about.partition("### Lab setup")
    about_main = about_main.replace(
        "Solutions are folded under each exercise.",
        "Teachers get worked solutions through the Educator Program.")
    lab_setup = "## Set up the lab" + lab.rstrip() + "\n"

    vdir = SITE / "content" / "courses" / COURSE / VERSION
    vdir.mkdir(parents=True, exist_ok=True)
    total = sum(l["minutes"] for l in LESSONS)

    (SITE / "content" / "courses" / COURSE / "_index.en.md").write_text(fm(dict(
        title="Protect data with Plakar",
        layout="course",
        current=VERSION,
        summary="Backup, restore, integrity, retention and scheduling, practised end to end on your own machine.",
    )))

    (vdir / "_index.en.md").write_text(fm(dict(
        title="Protect data with Plakar",
        layout="course-version",
        summary="Backup, restore, integrity, retention and scheduling, practised end to end on your own machine.",
        level="beginner",
        duration_hours=round(total / 60),
        prerequisites=["Comfortable with a Unix shell: files, directories, environment variables"],
        objectives=[
            "Explain the 3-2-1 rule, RPO and RTO, and apply them with independent stores",
            "Back up, restore and prove a restore is identical to the source",
            "Detect corruption and explain why independent copies matter",
            "Protect encryption keys without exposing them",
            "Write, preview and apply a retention policy",
            "Schedule verified backups and make failures visible",
        ],
        skills=["Backup", "Restore and restore drills", "Integrity verification", "Key management", "Off-site replication", "Retention policies", "Scheduling and monitoring"],
        plakar=">=1.1.8 <1.2",
        teacher_resources=True,
        certificate="none",
        version="1.0.0",
        status="published",
    )) + "\n" + demote(about_main.strip()) + "\n")

    keys = list(secs.keys())
    for les in LESSONS:
        if les["n"] <= 10:
            key = next(k for k in keys if k.startswith(f"Module {les['n']} "))
        else:
            key = next(k for k in keys if k.startswith("Capstone"))
        body = secs[key]
        goal = ""
        lines = body.strip().splitlines()
        if lines and GOAL_RE.match(lines[0]):
            goal = GOAL_RE.match(lines[0]).group(1)
            goal = goal[:1].upper() + goal[1:]
            body = "\n".join(lines[1:]).strip() + "\n"
        exercises = []
        solution_ref = ""
        if "### Exercises" in body:
            body, _, ex = body.partition("### Exercises")
            exercises = parse_exercises(ex)
        if les["n"] == 11:
            body, _, ref = body.partition("- Reference solution")
            solution_ref = "Reference solution" + ref
        if les["n"] == 1:
            body = body.replace("### Create a store", lab_setup + "\n### Create a store", 1)
        body = demote(body.strip()) + "\n"

        ldir = vdir / les["slug"]
        (ldir / "exercises").mkdir(parents=True, exist_ok=True)
        meta = dict(
            title=les["title"],
            layout="lesson",
            weight=les["n"],
            summary=goal or les.get("summary", ""),
            duration_minutes=les["minutes"],
            lab=les["lab"],
            concepts=les["concepts"],
            objectives=les["objectives"],
            why=les["why"],
            expected_outcome=les["outcome"],
            check=les["check"],
            troubleshoot=les["troubleshoot"],
        )
        (ldir / "index.en.md").write_text(fm(meta) + "\n" + body)

        idir = INSTR / COURSE / VERSION / les["slug"]
        idir.mkdir(parents=True, exist_ok=True)
        for i, e in enumerate(exercises, 1):
            eid = f"e{i}"
            (ldir / "exercises" / f"{eid}.en.md").write_text(fm(dict(
                id=eid, weight=i, level=e["level"], gradable="rubric",
            )) + "\n" + e["prompt"] + "\n")
            (idir / f"{eid}.en.md").write_text(fm(dict(
                id=f"{VERSION}/{les['slug']}/{eid}", level=e["level"],
            )) + "\n" + e["solution"] + "\n")
        if solution_ref:
            (idir / "reference-solution.en.md").write_text(fm(dict(
                id=f"{VERSION}/{les['slug']}/reference")) + "\n" + dedent_details(solution_ref) + "\n")
        if not exercises and les["n"] < 11:
            print("no exercises for", les["slug"], file=sys.stderr)

    # Cheat sheet as a reference page of the version.
    app = next(k for k in keys if k.startswith("Appendix"))
    refdir = vdir / "reference"
    refdir.mkdir(exist_ok=True)
    body = secs[app]
    body = body.split("### Sources")[0]
    (refdir / "index.en.md").write_text(fm(dict(
        title="Cheat sheet", layout="lesson", weight=99, kind="reference",
        summary="Commands, exit codes and environment variables on one page.",
    )) + "\n" + demote(body.strip()) + "\n")


def dedent_details(s):
    out = []
    for line in s.splitlines():
        out.append(line[2:] if line.startswith("  ") else line)
    return "\n".join(out).strip()


if __name__ == "__main__":
    main()
