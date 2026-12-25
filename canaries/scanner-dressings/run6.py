"""run6.py SCANDIR LOGDIR: checks PREDICTION6.py. LOGDIR is a checkout of github.com/logpai/loghub at dd61d09. Writes results/real-logs.json: counts and log names, never a matched text."""
import base64, concurrent.futures as cf, glob, json, os, subprocess, sys
import run3
from dress import token
exec(next(l for l in open('run5.py') if l.startswith('LINE = ')))                     # run4 and run5 do their work on import, so only these pieces are taken
b = token().encode(); rows16 = [b[i:i + 16] for i in range(0, len(b), 16)]
src = open('run4.py').read(); exec(src[src.index('LOG = {'):src.index('\nif __name__')])
HEX = r's/^\s*[0-9a-f]{4,8}:?\s+((?:[0-9a-f]{2} ?){2,16}).*\n/my $h=$1;$h=~s{ }{}g;pack("H*",$h)/gme'
FORMS = {'decimal.log': LINE, 'decimal-lines.log': LINE, 'hexdump.log': HEX}
undo = lambda line, b: subprocess.run(['perl', '-0pe', line], input=b, capture_output=True, check=True).stdout
logs = sorted(glob.glob(os.path.join(sys.argv[2], '*', '*_2k.log'))); assert len(logs) == 16, len(logs)


def one(p):
    raw = open(p, 'rb').read(); lines = raw.splitlines(True); r = {'lines': len(lines)}
    base = {t: run3.scan(t, raw) for t in run3.BIN}; r['plain hits'] = {t: sum(c.values()) for t, c in base.items()}; after = {}
    for k, line in (('decimal line', LINE), ('hex dump line', HEX)):
        new = undo(line, raw); r[k] = {'changed': new != raw}
        after[line] = {t: run3.scan(t, new) for t in run3.BIN} if new != raw else base
        if new != raw: r[k].update({t: {'added': sum((after[line][t] - base[t]).values()), 'lost': sum((base[t] - after[line][t]).values())} for t in run3.BIN})
    for f, line in FORMS.items():
        with_it = b''.join(lines[:1000]) + LOG[f].encode() + b''.join(lines[1000:]); undone = undo(line, with_it)
        r[f] = {t: {'as printed': bool(run3.scan(t, with_it) - base[t]), 'after the line': bool(run3.scan(t, undone) - after[line][t])} for t in run3.BIN}
    print(os.path.basename(p), 'done', flush=True)
    return os.path.basename(p), r


with cf.ThreadPoolExecutor(6) as ex: out = dict(ex.map(one, logs))
json.dump(out, open('results/real-logs.json', 'w'), indent=1)
for k in ('decimal line', 'hex dump line'): print(k, 'changed', [n for n, r in out.items() if r[k]['changed']], [(n, r[k]) for n, r in out.items() if r[k]['changed']])
for f in FORMS:
    for t in run3.BIN: print(f, t, {w: sum(r[f][t][w] for r in out.values()) for w in ('as printed', 'after the line')}, 'missed after:', [n for n, r in out.items() if not r[f][t]['after the line']])
