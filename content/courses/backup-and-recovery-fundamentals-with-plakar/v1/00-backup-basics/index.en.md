---
title: "Backup basics"
layout: "lesson"
weight: 1
summary: "What a backup is, what it protects against, and the few rules every backup plan follows, before touching any tool."
duration_minutes: 40
lab: "none"
concepts: ["backup", "recovery-point-objective", "recovery-time-objective", "3-2-1-rule", "failure-domains"]
objectives: ["Name the incidents a backup must survive", "Tell a backup apart from a copy, a sync, RAID and a filesystem snapshot", "Set a recovery point objective (RPO) and a recovery time objective (RTO) for a dataset", "Apply the 3-2-1 rule and explain why a restore is the only proof"]
why: "Tools change; the questions do not. What could go wrong, how much can you afford to lose, how fast must you be back, and how do you know it will work? Answer those first and any backup tool, Plakar included, becomes a way to carry out a plan rather than a plan in itself."
expected_outcome: "You can say, for one dataset you care about, what it must survive, its RPO and RTO, and where its three copies would live."
check: [{"q": "A file is deleted by mistake on a laptop that syncs to a cloud drive. What happens to the cloud copy?", "options": ["It keeps the file forever", "It is deleted too, at the next sync", "It moves to a backup automatically", "Sync refuses to delete files"], "answer": 1, "explain": "A sync mirrors the current state, mistakes included. Some services keep a short trash, but that is not a versioned, independent backup."}, {"q": "Your backups run every night at 1:00. A disk dies at 18:00. What is the most you can lose?", "options": ["Nothing", "About 17 hours of work", "One week", "Only the files open at 18:00"], "answer": 1, "explain": "Everything since the last backup is lost. Backup frequency sets the recovery point objective (RPO)."}, {"q": "RAID 1 mirrors two disks. What does it protect against?", "options": ["Accidental deletion", "Ransomware", "One disk failing", "Fire in the server room"], "answer": 2, "explain": "RAID keeps a machine running when a disk fails. A deletion or an encryption by ransomware is mirrored to both disks at once."}, {"q": "When do you know a backup works?", "options": ["When the backup job reports success", "When the store grows", "When you have restored from it and compared the result", "When it is encrypted"], "answer": 2, "explain": "Only a restore proves the data can come back. A successful backup job proves that something was written."}]
troubleshoot: ["`rsync: command not found`: install it with your package manager, or skip the demo; the rest of the module needs no software.", "Not sure what data matters most? Ask what would hurt most if it vanished tonight, and what would take longest to rebuild."]
---

This module uses no backup tool. It sets out what any backup must achieve, so that every later module answers a question you already have.

## What goes wrong

Data is rarely lost in spectacular ways. The usual causes, roughly from most to least frequent:

| Incident | Example |
| --- | --- |
| Human error | A file deleted or overwritten, the wrong directory cleaned up |
| Hardware failure | A disk dies, a laptop will not boot |
| Software fault | A bug or a crash corrupts a file or a database |
| Theft or loss | A laptop left on a train, a phone stolen |
| Malicious action | Ransomware encrypts every file it can reach; an intruder deletes data |
| Site disaster | Fire, flood or power surge destroys every machine in one place |

Some incidents are noticed at once. Others, like silent corruption or an intrusion, are found weeks later. A plan has to cover both.

## Copies that are not backups

Several common mechanisms look like protection but each covers only part of the table above.

| Mechanism | Protects against | Does not protect against |
| --- | --- | --- |
| A manual copy on the same disk | A file overwritten by mistake | Disk failure, theft, ransomware |
| Sync (cloud drive, mirror) | Losing one device | Deletion and encryption: they are synced too |
| RAID | One disk failing | Deletion, corruption, ransomware, disaster |
| Filesystem snapshot | Recent mistakes, quickly undone | Losing the disk or the machine that holds them |

A **backup** is a copy that is:

- **separate** from the original, so the same incident cannot destroy both;
- **versioned**, so you can go back to before the mistake, the corruption or the attack;
- **restorable**, in a known time, by someone who knows how.

## A demo: sync is not a backup

Try this in a throwaway directory. It needs only a shell and `rsync`.

```sh
$ mkdir -p /tmp/sync-demo/src && cd /tmp/sync-demo
$ echo "important" > src/report.txt
$ rsync -a --delete src/ mirror/      # "back up" by mirroring
$ rm src/report.txt                   # a mistake
$ rsync -a --delete src/ mirror/      # the next scheduled run
$ ls mirror/
```

The mirror is empty: the mistake was faithfully copied. A versioned backup would still hold yesterday's `report.txt`. Clean up with `rm -rf /tmp/sync-demo`.

## How much can you lose, how fast must you be back

Two numbers turn "we need backups" into a plan.

| Objective | Question | Set by |
| --- | --- | --- |
| Recovery point objective (RPO) | How much recent work can you afford to lose? | How often you back up |
| Recovery time objective (RTO) | How long can you be without the data? | How fast you can restore, from where |

A shared document folder might accept an RPO of one day and an RTO of one hour. A shop's order database might need an RPO of minutes. A photo archive might accept a day of downtime. Different data, different numbers: set them per dataset, not per machine.

How far back you can go matters too. If corruption is noticed after three weeks, a backup history of one week is useless. How long you keep old versions is the **retention policy**.

## The 3-2-1 rule

The usual rule of thumb:

- **3** copies of the data: the original and two backups;
- on **2** kinds of storage, so one fault does not hit both;
- **1** of them off-site, out of reach of a local disaster.

Each copy should be its own **failure domain**: a different disk, place and set of credentials. Against ransomware, at least one copy should also be out of reach of the machines it protects: offline, or on storage those machines cannot write to or delete from.

## A restore is the only proof

A backup job that reports success proves that something was written. Only a restore, compared with the original, proves that the data comes back. Teams that never rehearse restores find out during the incident that a key is missing, a directory was excluded, or a restore takes three days.

Backups also need protecting. They hold a copy of everything, often on storage you trust less than the original, so they are **encrypted**, and the key is kept somewhere you can reach when the original machine is gone.

## Where the course goes from here

| Idea | Module |
| --- | --- |
| A versioned, encrypted, separate store | 2 and 3 |
| Restoring and proving the restore | 4 |
| Detecting corruption | 6 |
| Protecting the encryption key | 7 |
| Several independent copies, off-site | 8 |
| Retention policy | 9 |
| Backups that run on time and report failures | 10 |
| A full recovery drill, measured against RPO and RTO | 12 |
