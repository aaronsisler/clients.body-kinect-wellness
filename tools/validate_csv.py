#!/usr/bin/env python3
"""Sanity-check an upload CSV before importing it into WordPress.

Usage:
    python3 tools/validate_csv.py events/2026-12.csv [more.csv ...]

Checks: exact header, YYYY-MM-DD dates, HHMM 24-hour times, end after start,
organizer present and one of the known WordPress names,
required fields present, and dates fall in the file's month (warning only,
since a schedule can spill into the 1st of the next month).

Only for new months. CSVs through 2026-12 were uploaded before the organizer
column existed, are kept exactly as uploaded, and won't pass the header check.
"""
from __future__ import annotations

import csv
import datetime as dt
import re
import sys
from pathlib import Path

UPLOAD_HEADER = [
    "Event Start Date",
    "Event Start Time",
    "Event End Date",
    "Event End Time",
    "Event Name",
    "Event Category",
    "Event Venue Name",
    "Event Organizer Name",
    "Event Description",
]
# Must match the organizer names in the WordPress calendar exactly.
ORGANIZERS = {"Ryin Sanatna", "Tami Richards", "Terri Balog", "Guest Instructor"}
TIME_RE = re.compile(r"^([01]\d|2[0-3])[0-5]\d$")
REQUIRED = ["Event Start Date", "Event Start Time", "Event End Date", "Event End Time",
            "Event Name", "Event Category", "Event Venue Name", "Event Organizer Name"]


def check(path: Path) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    month = re.fullmatch(r"(\d{4})-(\d{2})", path.stem)
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows or rows[0] != UPLOAD_HEADER:
        return [f"header must be exactly: {','.join(UPLOAD_HEADER)}"], warnings
    for n, raw in enumerate(rows[1:], start=2):
        r = dict(zip(UPLOAD_HEADER, raw + [""] * (len(UPLOAD_HEADER) - len(raw))))
        where = f"line {n} ({r['Event Name'] or '?'})"
        for k in REQUIRED:
            if not r[k].strip():
                errors.append(f"{where}: missing {k}")
        org = r["Event Organizer Name"]
        if org and org not in ORGANIZERS:
            errors.append(f"{where}: organizer {org!r} is not one of {sorted(ORGANIZERS)}")
        try:
            start_d = dt.date.fromisoformat(r["Event Start Date"])
            end_d = dt.date.fromisoformat(r["Event End Date"])
        except ValueError:
            errors.append(f"{where}: dates must be YYYY-MM-DD")
            continue
        times = (r["Event Start Time"].zfill(4), r["Event End Time"].zfill(4))
        if not all(TIME_RE.match(t) for t in times):
            errors.append(f"{where}: times must be 24-hour HHMM (e.g. 0930, 1830)")
        elif (end_d, times[1]) <= (start_d, times[0]):
            errors.append(f"{where}: end is not after start")
        if month and (start_d.year, start_d.month) != (int(month[1]), int(month[2])):
            warnings.append(f"{where}: {start_d} is outside {path.stem}")
    return errors, warnings


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    failed = False
    for p in map(Path, argv):
        errors, warnings = check(p)
        status = "FAIL" if errors else "ok"
        print(f"{status:4}  {p}")
        for e in errors:
            print(f"      error:   {e}")
        for w in warnings:
            print(f"      warning: {w}")
        failed |= bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
