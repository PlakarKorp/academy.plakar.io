#!/usr/bin/env python3
"""Write English stand-ins for untranslated content and report translation status.

For every content/**/X.en.md and every other language, if X.<lang>.md is
missing, a copy marked `fallback: true` goes to .build/fallback/ (mounted as
content by hugo.toml). Translations record `source_hash`, the sha256 of the
English file they were made from; a mismatch is reported as outdated.

Writes .build/translation-status.json. Exit status is 0: missing and outdated
translations are reported, not failures.
"""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

LANGS = ["fr", "es", "pt-br"]
ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
OUT = ROOT / ".build" / "fallback"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mark_fallback(text):
    if not text.startswith("---\n"):
        raise SystemExit("front matter must start with ---")
    return "---\nfallback: true\nsitemap:\n  disable: true\n" + text[4:]


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    status = {}
    for en in sorted(CONTENT.rglob("*.en.md")):
        rel = en.relative_to(CONTENT)
        stem = en.name[: -len(".en.md")]
        row = status.setdefault(str(rel.parent / stem), {})
        src_hash = sha(en)
        for lang in LANGS:
            tr = en.with_name(f"{stem}.{lang}.md")
            if tr.exists():
                m = re.search(r'^source_hash:\s*"?([0-9a-f]{64})"?\s*$', tr.read_text(), re.M)
                row[lang] = "current" if m and m.group(1) == src_hash else "outdated"
                continue
            row[lang] = "missing"
            dst = OUT / rel.parent / f"{stem}.{lang}.md"
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(mark_fallback(en.read_text()))
    (ROOT / ".build").mkdir(exist_ok=True)
    (ROOT / ".build" / "translation-status.json").write_text(json.dumps(status, indent=2, sort_keys=True))
    totals = {lang: {} for lang in LANGS}
    for row in status.values():
        for lang, st in row.items():
            totals[lang][st] = totals[lang].get(st, 0) + 1
    for lang in LANGS:
        print(f"{lang}: " + ", ".join(f"{k} {v}" for k, v in sorted(totals[lang].items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
