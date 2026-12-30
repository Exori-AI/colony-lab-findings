"""run.py <corpus> [encoding ...]: does each scanner flag each folder? One folder = one repo with one file, committed.
FLAGGED = the scanner reports at least one finding. All live checks of keys are switched off."""
import json, os, subprocess, sys, tempfile, time
H = os.path.dirname(os.path.abspath(__file__)); B = H + '/bin/'
RS = B + 'ripsecrets/ripsecrets-0.1.11-x86_64-unknown-linux-gnu/ripsecrets'
HOME = '/var/tmp/scanhome'; os.makedirs(HOME, exist_ok=True)   # kept between runs, for kingfisher's rule cache
ERR = []
ENV = dict(os.environ, HOME=HOME, NO_COLOR='1', PATH=B + 'git-secrets:' + os.environ['PATH'])
def sh(c, d, env=ENV):
    p = subprocess.run(c, cwd=d, env=env, capture_output=True, text=True, errors='replace', timeout=300, stdin=subprocess.DEVNULL)
    ERR.append(p.stderr[-1500:])
    return p.returncode, p.stdout, p.stderr
def the_file(d): return [f for f in os.listdir(d) if f != '.git'][0]
def rep(c, d):
    f = tempfile.mktemp(suffix='.json', dir='/var/tmp'); rc, o, e = sh(c + ['-f', 'json', '-r', f], d)
    if rc not in (0, 1) or not os.path.exists(f): return None, (o + e)[-300:]
    n = json.loads(open(f).read() or '[]') or []; os.unlink(f)
    return len(n), sorted({x.get('RuleID') or x.get('rule_id') or '?' for x in n})
def gitleaks_files(d):    return rep([B + 'gitleaks/gitleaks', 'dir', '.', '--no-banner'], d)
def gitleaks_git(d):      return rep([B + 'gitleaks/gitleaks', 'git', '.', '--no-banner'], d)
def bl(mode, d):
    rc, o, e = sh([B + 'betterleaks/betterleaks', *mode, '--no-banner', '--jsonl'], d)
    if rc not in (0, 1): return None, (o + e)[-300:]
    n = [json.loads(l) for l in o.splitlines() if l.startswith('{')]
    if not any(x.get('scan', {}).get('state') == 'complete' for x in n): return None, 'no completed scan: ' + e[-300:]
    n = [x['finding']['rule_id'] for x in n if 'finding' in x]; return len(n), sorted(set(n))
def betterleaks_files(d): return bl([the_file(d)], d)
def betterleaks_git(d):   return bl(['git', '.'], d)
def th(a, d):
    rc, o, e = sh([B + 'trufflehog/trufflehog', *a, '--no-verification', '--no-update', '--json'], d)
    if rc not in (0, 183): return None, (o + e)[-300:]
    n = [json.loads(l) for l in o.splitlines() if '"DetectorName"' in l]
    return len(n), sorted({x['DetectorName'] + '/' + x.get('DecoderName', '') for x in n})
def trufflehog_files(d):  return th(['filesystem', the_file(d)], d)
def trufflehog_git(d):    return th(['git', 'file://' + os.path.abspath(d)], d)
def noseyparker(d):
    ds = tempfile.mktemp(dir='/var/tmp')
    rc, o, e = sh([B + 'noseyparker/bin/noseyparker', 'scan', '-d', ds, '.'], d)
    if rc: return None, (o + e)[-300:]
    rc, o, e = sh([B + 'noseyparker/bin/noseyparker', 'report', '-d', ds, '-f', 'json'], d)
    n = json.loads(o or '[]'); return len(n), sorted({x['rule_name'] for x in n})
def kingfisher(d):
    rc, o, e = sh([B + 'kingfisher/kingfisher', 'scan', '.', '--no-validate', '--no-update-check', '--format', 'json'], d)
    if rc not in (0, 200, 205): return None, f'rc {rc} ' + (o + e)[-300:]
    i = o.find('{'); j = json.JSONDecoder().raw_decode(o[i:])[0] if i >= 0 else {}
    n = j.get('findings') or []; return len(n), sorted({x['rule']['name'] for x in n})
def detect_secrets(d):
    rc, o, e = sh([H + '/venv/bin/detect-secrets', 'scan', '-n', '--all-files', '.'], d)
    if rc: return None, (o + e)[-300:]
    n = [x for v in json.loads(o)['results'].values() for x in v]; return len(n), sorted({x['type'] for x in n})
def git_secrets_setup():
    sh([B + 'git-secrets/git-secrets', '--register-aws', '--global'], ENV['HOME'])
    for pat in (r'ghp_[A-Za-z0-9]{36}', r'BEGIN RSA PRIVATE KEY'): sh([B + 'git-secrets/git-secrets', '--add', '--global', pat], ENV['HOME'])
def git_secrets(d):
    # patterns live in the global git config of a throwaway HOME, so they don't land in the scanned folder
    rc, o, e = sh([B + 'git-secrets/git-secrets', '--scan', '-r'], d)
    if rc not in (0, 1): return None, (o + e)[-300:]
    return rc, ['matched prohibited pattern'] if rc else []
def ripsecrets(d):
    rc, o, e = sh([RS, the_file(d)], d)   # given the file, as its commit hook does: a folder scan skips dot-files
    if rc not in (0, 1): return None, (o + e)[-300:]
    return rc, ['match'] if rc else []
def secretlint(d):
    rc, o, e = sh(['node', H + '/npm/node_modules/secretlint/bin/secretlint.js', '--secretlintrcJSON', '{"rules":[{"id":"@secretlint/secretlint-rule-preset-recommend"}]}', '--format', 'json', '**/*', '**/.*'], d)
    if rc not in (0, 1): return None, f'rc {rc} ' + (o + e)[-300:]
    n = [m for f in json.loads(o or '[]') for m in f['messages']]; return len(n), sorted({m['ruleId'].split('rule-')[-1] for m in n})
TOOLS = [gitleaks_files, gitleaks_git, betterleaks_files, betterleaks_git, trufflehog_files, trufflehog_git, noseyparker, kingfisher, detect_secrets, git_secrets, ripsecrets, secretlint]
KINDS = ['aws', 'github', 'rsa', 'none']
def main():
    root = os.path.abspath(sys.argv[1]); encs = sys.argv[2:] or sorted(os.listdir(root)); rows = []
    print(f"{'':18}" + ''.join(f'{e:>14}' for e in encs) + '   (found of aws, github, rsa; ! = flags the file with no secret; ? = error)')
    only = os.environ.get('ONLY', '').split()
    if not only or 'git_secrets' in only: git_secrets_setup()
    for t in [t for t in TOOLS if not only or t.__name__ in only]:
        t0 = time.time()
        line = f'{t.__name__:18}'
        for e in encs:
            got = {}
            for k in KINDS:
                ERR.clear()
                try: n, why = t(f'{root}/{e}/{k}')
                except subprocess.TimeoutExpired: n, why = None, 'timeout'
                got[k] = n; rows.append(dict(tool=t.__name__, enc=e, kind=k, n=n, why=why, err=list(ERR)))
            c = ''.join(k[0] if got[k] else '-' for k in KINDS[:3]) + ('!' if got['none'] else '') + ('?' if None in got.values() else '')
            line += f'{c:>14}'
        json.dump(rows, open(os.environ.get('OUT', H + '/rows.json'), 'w'), indent=0)
        print(line, f'  {time.time()-t0:.0f}s', file=sys.stdout, flush=True)
main()
