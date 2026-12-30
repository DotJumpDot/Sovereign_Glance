"""Validate the Thai column of src/docs/glossary.csv.

Run from anywhere with the repo venv:

    .venv/Scripts/python.exe -X utf8 Tool/thai-glossary/validate.py

Checks:
  - header has the 10 expected columns in order (..., notes, thai)
  - 567 data rows, each with exactly 10 fields
  - `thai` non-empty for every row
  - `thai` is Thai script only: no CJK, no Latin letters, no digits
  - no leftover placeholder text (TODO / ?)
Exit 0 = OK; exit 1 = problems listed.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = ROOT / "src" / "docs" / "glossary.csv"
EXPECTED_HEADER = [
    "chinese", "chinese_tw", "english", "ja_jp", "vietnamese",
    "turkish", "category", "subcategory", "notes", "thai",
]
EXPECTED_ROWS = 567

THAI_RE = re.compile(r"[\u0e00-\u0e7f]")
CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")
LATIN_RE = re.compile(r"[A-Za-z]")
DIGIT_RE = re.compile(r"[0-9]")


def main() -> int:
    problems: list[str] = []
    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        print("glossary.csv is empty")
        return 1
    header, data = rows[0], rows[1:]
    if header != EXPECTED_HEADER:
        problems.append(f"header mismatch: {header!r}")
    if len(data) != EXPECTED_ROWS:
        problems.append(f"expected {EXPECTED_ROWS} rows, found {len(data)}")
    for i, row in enumerate(data, start=2):  # 1-based line incl. header
        if len(row) != len(EXPECTED_HEADER):
            problems.append(f"line {i}: {len(row)} fields (want {len(EXPECTED_HEADER)})")
            continue
        thai = row[-1].strip()
        cn = row[0]
        if not thai:
            problems.append(f"line {i} [{cn}]: empty thai")
            continue
        if not THAI_RE.search(thai):
            problems.append(f"line {i} [{cn}]: no Thai character in {thai!r}")
        if CJK_RE.search(thai):
            problems.append(f"line {i} [{cn}]: CJK left in {thai!r}")
        if LATIN_RE.search(thai):
            problems.append(f"line {i} [{cn}]: Latin letters in {thai!r}")
        if DIGIT_RE.search(thai):
            problems.append(f"line {i} [{cn}]: digits in {thai!r}")
        if "TODO" in thai or thai == "?":
            problems.append(f"line {i} [{cn}]: placeholder {thai!r}")
    if problems:
        print(f"FAILED: {len(problems)} problem(s)")
        for p in problems[:80]:
            print(" ", p)
        return 1
    print(f"OK: {len(data)} rows, header ok, thai column valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
