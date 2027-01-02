"""Does GitHub's /activity list miss pushes of its own? Each entry names the commit before and after, so a missing one breaks the chain.

python3 chain.py owner/repo [branch] [--log FILE]   no sign-in; 1 request per 100 pushes of the last 30 days
python3 chain.py --test                             no network

Joins the last 30 days of a branch (default main) up by commit, and compares the newest entry with what `git ls-remote` says.
--log: a file with one pushed commit per line, from your own records: says which of them no entry ends on.
It can't see a push that was undone again with nothing listed in between (A to B, B to A, both missing).
Exit 0: the chain is whole and ends at the branch's tip. 1: it isn't. 2: couldn't tell."""
import json
import subprocess
import sys

from pushlists import API, pages


def breaks(rows):
    """Entries, newest first as GitHub lists them, whose 'before' no other entry ends on. The oldest one always is, and isn't counted."""
    ends = {r['after'] for r in rows}
    return [r for r in rows[:-1] if r['before'] not in ends and set(r['before']) != {'0'}]


def test():
    r = lambda b, a: {'before': b, 'after': a}
    whole = [r('c', 'd'), r('b', 'c'), r('a', 'b')]
    assert breaks(whole) == []
    assert breaks([whole[0], whole[2]]) == [whole[0]], 'the middle one is gone'
    assert breaks([r('0000', 'd'), whole[2]]) == [], 'a branch made anew'
    assert main(['o/r', '--log', '/no/such/file']) == 2, 'a log that is not there'
    assert main(['o/r', '--log']) == 2, 'no file named'
    assert main(['o/r', '--log', '/dev/null']) == 2, 'an empty log'
    print('ok')


def main(a):
    if a == ['--test']:
        return test()
    log = None
    if '--log' in a:  # read before the network call: a typo here is "couldn't tell", not a broken chain
        i = a.index('--log')
        try:
            log = set(open(a[i + 1]).read().split())
        except (IndexError, OSError, UnicodeDecodeError) as e:
            print(f"can't read the --log file, {type(e).__name__}: {e}"); return 2
        if not log:
            print('the --log file is empty'); return 2
        del a[i:i + 2]
    if not a:
        print(__doc__); return 2
    repo, ref = a[0], 'refs/heads/' + (a[1] if len(a) > 1 else 'main')
    try:
        rows = pages(f'{API}{repo}/activity?per_page=100&time_period=month&ref={ref}')
        tip = subprocess.run(['git', 'ls-remote', f'https://github.com/{repo}', ref], capture_output=True, text=True, check=True).stdout.split()[0]
    except Exception as e:
        print(f"{repo}: can't tell, {type(e).__name__}: {e}"); return 2
    if len(rows) < 2:
        print(f"{repo}: can't tell, {len(rows)} entries"); return 2
    b = breaks(rows)
    print(f"{repo} {ref}: {len(rows)} entries, {rows[-1]['timestamp']} to {rows[0]['timestamp']}, {len(b)} breaks, newest entry {'is' if rows[0]['after'] == tip else 'IS NOT'} the tip")
    for r in b:
        print('  nothing listed ends on', r['before'][:12], 'which', r['after'][:12], r['timestamp'], 'starts from')
    if log:
        mine, ends = log, {r['after'] for r in rows}
        print(f'  {len(mine)} commits in your log, {len(mine & ends)} are where an entry ends')
        for m in sorted(mine - ends):
            print('  not one:', m)
    return 1 if b or rows[0]['after'] != tip else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
