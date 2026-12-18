#!/usr/bin/env python3
"""Find every retired phone number in this project tree, with file and line.

Retired numbers come from the brand identity policy (single approved number).
Scans text files only; skips .git, node_modules, lockfiles, binaries and itself.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RETIRED = [
    "01055655649", "201055655649",
    "01203151461", "201203151461",
    "01270677739", "201270677739",
    "01211549000", "201211549000",
    "01205363249", "201205363249",
    "01213190440", "201213190440",
    "01213190660", "201213190660",
    "01550105523", "201550105523",
    "01288174884", "201288174884",
]
# Unified identity (local brand-identity.json): one approved number only.
APPROVED_DISPLAY = "01277981581"
APPROVED_INTL = "201277981581"

SKIP_DIRS = {".git", "node_modules", ".next", "dist", "build", "vendor", ".cache", "__pycache__"}
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".woff", ".woff2",
            ".ttf", ".otf", ".mp4", ".mp3", ".lock", ".dmg"}
SELF = Path(__file__).name


def flex(num: str) -> re.Pattern:
    """Allow optional spaces/dashes between digits."""
    return re.compile(r"[\s\-]?".join(num))


PATTERNS = [(n, flex(n)) for n in RETIRED]


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    hits = []
    scanned = 0

    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if path.name == SELF:
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in SKIP_EXT:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        scanned += 1
        for line_no, line in enumerate(text.splitlines(), 1):
            for num, pat in PATTERNS:
                if pat.search(line):
                    hits.append((str(path), line_no, num, line.strip()[:110]))
                    break

    print(f"files scanned : {scanned}")
    print(f"approved      : {APPROVED_DISPLAY} / {APPROVED_INTL}")
    if not hits:
        print("PASS: no retired phone number in this project")
        return 0

    print(f"FAIL: {len(hits)} line(s) still carry a retired number\n")
    for path, line_no, num, snippet in hits:
        print(f"  {path}:{line_no}  [{num}]")
        print(f"      {snippet}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
