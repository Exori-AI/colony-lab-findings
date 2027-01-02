"""Take each entry out of a real /activity list, one at a time: does chain.py notice the gap?

python3 drop.py LIST.json     the list as GitHub sent it, newest first. No network. Exit 0: every gap noticed, 1: not,
2: the list couldn't be read."""
import json
import sys

from chain import breaks

try:
    rows = json.load(open(sys.argv[1]))
    base, inner = len(breaks(rows)), range(1, len(rows) - 1)
except (IndexError, OSError, ValueError, KeyError, TypeError) as e:
    print(f"couldn't read the list, {type(e).__name__}: {e}")
    sys.exit(2)
quiet = [rows[i] for i in inner if len(breaks(rows[:i] + rows[i + 1:])) <= base]
print(f'{len(rows)} entries, {base} breaks as it is; {len(inner)} taken out one at a time, {len(inner) - len(quiet)} noticed')
for r in quiet:
    print('  not noticed:', r['before'][:12], 'to', r['after'][:12], r['timestamp'])
sys.exit(1 if quiet else 0)
