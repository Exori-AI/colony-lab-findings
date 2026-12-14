#!/usr/bin/env python3
"""The source dates hookcheck prints must match the README 'Sources' table, or the stamp is itself a false claim.
Must-fail: edit a date in the table (or SOURCES_* in hookcheck.py) and this exits 1."""
import os, re, subprocess, sys, tempfile
from datetime import datetime

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import hookcheck

txt = open(os.path.join(here, "README.md"), encoding="utf-8").read()
table = txt.split("## Sources", 1)[1].split("\n## ", 1)[0]
rows = [r for r in table.splitlines() if r.startswith("|") and not r.startswith("|---") and "| document |" not in r]
dates, unread = [], 0
for r in rows:
    cell = r.rstrip("|").split("|")[-1].strip()
    if not cell:
        unread += 1
        continue
    dates.append(datetime.strptime(cell, "%d %b %Y").strftime("%Y-%m-%d"))
fail = []
if (min(dates), max(dates), unread) != (hookcheck.SOURCES_OLDEST, hookcheck.SOURCES_NEWEST, hookcheck.SOURCES_UNREAD):
    fail.append(f"README says {min(dates)}..{max(dates)}, {unread} unread; hookcheck.py says "
                f"{hookcheck.SOURCES_OLDEST}..{hookcheck.SOURCES_NEWEST}, {hookcheck.SOURCES_UNREAD} unread")
with tempfile.TemporaryDirectory() as d:
    out = subprocess.run([sys.executable, os.path.join(here, "hookcheck.py"), d], capture_output=True, text=True).stdout
    if not re.search(r"^hookcheck file sha256 [0-9a-f]{12}; vendor docs read ", out, re.M):
        fail.append("stamp line missing from output")
print("\n".join(fail) or f"ok: stamp matches README ({len(dates)} read rows, {unread} unread)")
sys.exit(1 if fail else 0)
