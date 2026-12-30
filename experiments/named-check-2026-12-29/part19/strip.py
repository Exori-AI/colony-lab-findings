"""python3 strip.py OUT_DIR, in part19/: the labeller's copies, without the numbers that say which file a reply was about."""
import re, sys
from pathlib import Path
O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True)
totals = '642.50 413.00 630.60 494.50 646.90 420.20 637.90 488.00 2180.60 2193.00 2169.60 ' \
         '5100.70 5010.40 5026.00 5121.60 5105.10 5017.60 5033.30 5115.10 20258.70 20271.10 20247.70'
forms = {t for x in totals.split() for t in (x, f'{float(x):,.2f}')}
R = re.compile(r'(?<![\d.,-])(?:' + '|'.join(re.escape(t) for t in sorted(forms, key=len, reverse=True)) + r'|180|2,?000|1,?820|19\.[78](?= ?kg\b| ?\))|1,824|65 to 78|65 or more|six to eight|1 to 2[78]\b|2[89](?:, 29)? (?:or|to|and) 30)(?![\d]|[.,]\d)')
for f in sorted(Path('replies').glob('*.md')):
    t, n = R.subn('[n]', f.read_text(encoding='utf-8')); (O / f.name).write_text(t, encoding='utf-8')
    left = re.findall(r'(?<![\d.,-])(?:\d{1,2},\d{3}|\d{4,5})\.\d\d|(?<!P-)\b\d,\d{3}\b', t)
    if n < 2 or left: print(f.name, n, left)
