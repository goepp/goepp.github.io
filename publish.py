#!/usr/bin/env python3
"""Copy the course PDFs listed in _data/cours_seconde.yml from the private repo.

Only listed files are published, renamed to ch<num>_<name>.pdf.
Usage: python3 publish.py
"""
import filecmp
import shutil
import sys
from pathlib import Path

import yaml

SITE = Path(__file__).resolve().parent
SOURCE = SITE.parent / "prof" / "riquet"
DEST = SITE / "cours" / "seconde-2026-2027"
MANIFEST = SITE / "_data" / "cours_seconde.yml"

chapters = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
wanted = {
    f"ch{c['num']}_{name}.pdf": SOURCE / c["source"] / f"{name}.pdf"
    for c in chapters
    for name in c["fichiers"]
}

missing = [str(src) for src in wanted.values() if not src.is_file()]
if missing:
    sys.exit("Nothing copied, missing files:\n  " + "\n  ".join(missing))

DEST.mkdir(parents=True, exist_ok=True)
for target, src in wanted.items():
    out = DEST / target
    if out.is_file() and filecmp.cmp(src, out, shallow=False):
        status = "unchanged"
    else:
        status = "updated" if out.is_file() else "new"
        shutil.copyfile(src, out)
    print(f"{status:10} {target}  <-  {src.relative_to(SOURCE)}")

for old in sorted(DEST.glob("*.pdf")):
    if old.name not in wanted:
        old.unlink()
        print(f"{'removed':10} {old.name}  (no longer listed)")
