#!/bin/bash
# What do date readers do with 2016-12-31T23:59:60Z, a second that really happened, and with a 61st second that didn't?
# bash leap.sh        a reader that isn't installed is left out, and said so. Reads no files, writes none.
TIMES="2016-12-31T23:59:60Z 2015-06-30T23:59:60Z 2026-12-31T23:59:60Z 2026-12-31T12:34:60Z 2026-12-31T23:59:61Z"
have() { command -v "$1" >/dev/null 2>&1; }
row() { printf '  %-32s %s\n' "$1" "$(tail -n 1)"; }
for T in $TIMES; do
  echo "$T"
  if have python3; then
    python3 -c 'import datetime as d,sys; print(d.datetime.fromisoformat(sys.argv[1].replace("Z","+00:00")).isoformat())' $T 2>&1 | row "Python datetime.fromisoformat"
    python3 -c 'import datetime as d,sys; print(d.datetime.strptime(sys.argv[1],"%Y-%m-%dT%H:%M:%SZ").isoformat())' $T 2>&1 | row "Python datetime.strptime"
    python3 -c 'import time,calendar,sys; t=time.strptime(sys.argv[1],"%Y-%m-%dT%H:%M:%SZ"); print("second", t.tm_sec, "-> as a Unix number", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(calendar.timegm(t))))' $T 2>&1 | row "Python time.strptime"
    python3 -c 'import sys,email.utils as e; t=sys.argv[1]; m="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[int(t[5:7])-1]; print(e.parsedate_to_datetime(f"{t[8:10]} {m} {t[:4]} {t[11:19]} +0000").isoformat())' $T 2>&1 | row "Python email.utils"
    python3 -c 'import sqlite3,sys; print(sqlite3.connect(":memory:").execute("select datetime(?)",(sys.argv[1],)).fetchone()[0] or "NULL, no error")' $T 2>&1 | row "SQLite datetime()"
  fi
  have node && node -e 'const d=new Date(process.argv[1]); console.log(isNaN(d) ? "Invalid Date" : d.toISOString())' $T 2>&1 | row "Node new Date()"
  have perl && perl -MTime::Piece -e 'print Time::Piece->strptime($ARGV[0],"%Y-%m-%dT%H:%M:%SZ")->datetime, "\n"' $T 2>&1 | row "Perl Time::Piece"
  date --version >/dev/null 2>&1 && date -u -d "$T" +%Y-%m-%dT%H:%M:%SZ 2>&1 | row "GNU date -d"
done
echo versions
for p in python3 node perl; do have $p || echo "  $p: not installed, left out"; done
have python3 && python3 -c 'import sys,sqlite3; print("  Python", sys.version.split()[0], " SQLite", sqlite3.sqlite_version)'
have node && echo "  Node $(node --version)"
have perl && perl -e 'printf "  Perl %vd\n", $^V'
date --version >/dev/null 2>&1 && echo "  $(date --version | head -n 1)" || echo "  GNU date: not here, left out"
