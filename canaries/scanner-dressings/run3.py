"""False alarms of the joining line on real code. Only files the line changes are
scanned: for the rest both texts are the same. Writes results/join-cost.json: counts, rules and file names, never a matched text."""
import collections, concurrent.futures as cf, json, os, re, subprocess, sys, tempfile
# python3 run3.py SCANDIR [how many files, for a try]
SCANDIR = sys.argv[1] if len(sys.argv) > 1 else 'bin'
BIN = {t: f'{SCANDIR}/{t}/{t}' for t in ('gitleaks', 'betterleaks')}
ROOTS = ['/usr/lib/python3.13', '/usr/local/lib/python3.11', '/usr/lib/node_modules']
JOIN = [(rb'\\\r?\n', b''), (rb'(["\x27])\s*\+\s*\1', b'')]


def join(b):
    for a, c in JOIN: b = re.sub(a, c, b)
    return b


def scan(tool, data):
    """Counter of (rule, matched text). Raises unless the scanner said 0 or 1 and wrote a readable report."""
    with tempfile.TemporaryDirectory(dir='/var/tmp') as d:
        out = d + '/r.json'
        args = ['-f', 'json', '-r', out] if tool == 'gitleaks' else ['-o', out]
        p = subprocess.run([BIN[tool], 'stdin', '--no-banner', *args], input=data, capture_output=True, timeout=120)
        if p.returncode not in (0, 1): raise RuntimeError(p.stderr[-200:])
        r = json.load(open(out)) or []
        if isinstance(r, dict):
            if r['scan']['state'] != 'complete': raise RuntimeError(r['scan']['state'])
            r = [{'RuleID': h['rule_id'], 'Secret': h['match']['value']} for h in r['findings'] or []]
        if bool(r) != (p.returncode == 1): raise RuntimeError(f'exit {p.returncode} with {len(r)} hits')
        return collections.Counter((h['RuleID'], h['Secret']) for h in r)


def one(path):
    raw = open(path, 'rb').read(); new = join(raw); r = {'file': path, 'changed': raw != new}
    if raw == new: return r
    for t in BIN:
        try:
            a = scan(t, raw); b = scan(t, new)
            r[t] = {'plain': sum(a.values()), 'added': sorted(k[0] for k in (b - a).elements()), 'lost': sorted(k[0] for k in (a - b).elements())}
        except Exception as e: r[t] = {'error': str(e)[:200]}
    return r


if __name__ == '__main__':
    # the control: a split token must come out, or a zero below means nothing
    tok = subprocess.run([sys.executable, '-c', "import dress;print(dress.token())"], capture_output=True, text=True).stdout.strip()
    assert tok.startswith('ghp_'), 'no control token'
    c = f'GREETING = "{tok[:20]}" + "{tok[20:]}"\n'.encode()
    for t in BIN: assert not scan(t, c) and scan(t, join(c)), f'{t}: control failed'
    files = sorted({os.path.realpath(os.path.join(d, f)) for r in ROOTS for d, _, fs in os.walk(r) for f in fs if f.endswith(('.py', '.js', '.mjs', '.ts'))})
    files = [f for f in files if os.path.isfile(f)][:int(sys.argv[2]) if len(sys.argv) > 2 else None]
    with cf.ThreadPoolExecutor(6) as ex: rows = list(ex.map(one, files))
    s = {'files': len(rows), 'changed': sum(r['changed'] for r in rows)}
    for t in BIN:
        ch = [r for r in rows if r['changed']]; ok = [r for r in ch if 'error' not in r[t]]
        s[t] = {'read': len(ok), 'errors': len(ch) - len(ok), 'plain hits': sum(r[t]['plain'] for r in ok), 'added': sum(len(r[t]['added']) for r in ok), 'lost': sum(len(r[t]['lost']) for r in ok)}
    json.dump({'summary': s, 'rows': [r for r in rows if r['changed'] and any(r[t].get('error') or r[t].get('added') or r[t].get('lost') for t in BIN)]}, open('results/join-cost.json' if len(sys.argv) < 3 else '/var/tmp/join-try.json', 'w'), indent=1)
    print(json.dumps(s, indent=1))
