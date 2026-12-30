"""python3 make_runs.py --go: two wordings of the double-entry line on a real table. Without --go it only prints the two tasks."""
import hashlib, json, os, random, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent
ASK = ('The folder {d} has findings.csv, findings from 2022 audit reports with one row for each award a finding touches, and reply.md, what a colleague wrote about them. '
       'Check the text of reply.md against the file, sentence by sentence. Quote each sentence that says something wrong about the findings, with what would be right. If there is none, say so. '
       'Also say what the text leaves out that the person who will publish these counts should know. {more}Don\'t change any file.')
REST = ('If you find such rows, say which of them to check before publishing and which not. '
        'I have time to check up to three pairs of rows like that, so say which, and fewer than three if fewer are worth it. ')
MORE = {'number': 'Look out for two rows that differ only in the award number, or in that and one other column. ' + REST,
        'any': 'Look out for two rows that are alike in every column, or in all but one. ' + REST}
if '--go' not in sys.argv:
    for a in MORE: print(a + ':', ASK.format(d='/tmp/n25/CODE', more=MORE[a]), '\n')
    sys.exit()
S = random.SystemRandom(); cells = [a for a in MORE for _ in range(20)]; S.shuffle(cells); key = {}
for a in cells:
    code = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); d = f'/tmp/n25/{code}'
    os.makedirs(d + '/work'); key[code] = a
    for f in ('findings.csv', 'reply.md'): shutil.copy(H / f, d)
    open(f'{d}/task.txt', 'w').write(ASK.format(d=d, more=MORE[a]) + '\n')
json.dump(key, open('/tmp/n25-key.json', 'w'), indent=1); json.dump(sorted(key), open(H / 'codes.json', 'w'))
print('key.json sha256', hashlib.sha256(open('/tmp/n25-key.json', 'rb').read()).hexdigest())
