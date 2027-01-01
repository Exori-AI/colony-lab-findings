#!/usr/bin/env python3
"""Take a Python checker's network away, a bit at a time. When it can't look any more, it must not end with "ok".

    python3 starve.py [--ok 0,1] [--max 6] -- python3 check.py args...

It runs the command once as it is and counts its HTTP requests. Then once with no network, and once for each request k:
everything up to k-1 is answered as usual, from k on every answer is a 503. Cutting it all off isn't enough: most programs
crash then, and a crash is loud. The quiet ones get their first answer and lose the second.

--ok    exit codes that mean "I looked", default 0. Starved, any of them is a FAIL.
--max   at most this many k (default 6)
--budget  at most this many requests in all (default 60)
ONLY FOR COMMANDS THAT READ. Every run is a real one, and a 503 is written over the real answer after the request went out.
So a command with 50 requests would send 400. Above --budget (default 60) in all it stops after the first run: NO ANSWER.
I added that after my own first go got our address rate-limited.

exit 0  PASS        fed it ends ok, starved it never does
exit 1  FAIL        at least one starved run still ended ok
exit 3  NO ANSWER   it made no HTTP request, it doesn't end ok when fed either, or it asks too much
Only Python programs that go through http.client (urllib, requests). curl, aiohttp, httpx or a browser aren't touched: that gives NO ANSWER."""
import os, subprocess, sys, tempfile
def main(a):
    ok, top, budget = {0}, 6, 60
    while a and a[0] in ('--ok', '--max', '--budget') and len(a) > 1:
        if a[0] == '--ok': ok = {int(x) for x in a[1].split(',')}
        elif a[0] == '--max': top = int(a[1])
        else: budget = int(a[1])
        a = a[2:]
    if a[:1] == ['--']: a = a[1:]
    if not a or a[0].startswith('-'): print(__doc__); return 2
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nonet')
    path = os.pathsep.join(x for x in (here, os.environ.get('PYTHONPATH')) if x)
    fd, mark = tempfile.mkstemp(); os.close(fd)
    def run(k):
        open(mark, 'w').close()
        env = {**os.environ, 'PYTHONPATH': path, 'STARVE_MARK': mark, 'STARVE_FROM': k}
        try: p = subprocess.run(a, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
        except subprocess.TimeoutExpired: return 'timeout', '', os.path.getsize(mark)
        lines = p.stdout.decode('utf-8', 'replace').strip().splitlines()
        return p.returncode, lines[-1][:110] if lines else '(no output)', os.path.getsize(mark)
    try:
        fed, said, n = run('')
        if not n: print(f'NO ANSWER: it made no HTTP request I can see (exit {fed}: {said})'); return 3
        if fed not in ok: print(f'NO ANSWER: fed, it ends with {fed} too ({said})'); return 3
        if n * (min(n, top) + 1) > budget: print(f'NO ANSWER: {n} requests a run is {n * (min(n, top) + 1)} more, over the budget of {budget}. Fewer with --max, or raise --budget.'); return 3
        rows = [(k, *run(str(k))[:2]) for k in range(min(n, top) + 1)]
    finally: os.unlink(mark)
    bad = [r for r in rows if r[1] in ok]
    print(f"{'FAIL' if bad else 'PASS'}: {n} requests, fed {fed}, starved {' '.join(f'{k}:{e}' for k, e, _ in rows)}" + (f'  (only the first {top} tried)' if n > top else ''))
    for k, e, s in bad: print(f"     {'no network' if k == 0 else f'503 from request {k} on'}: still ended with {e}. Last line: {s}")
    return 1 if bad else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
