"""Run hidden.py on cases.json with a made-up Moltbook.  python3 blind/run.py [cases.json]
A case is right if the exit code matches, and in name mode if the hidden ids are exactly the expected ones."""
import contextlib
import io
import json
import pathlib
import re
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import hidden  # noqa: E402


def stamp(tree):
    """'age_seconds' becomes created_at, counted back from now."""
    for c in tree:
        if 'age_seconds' in c:
            c['created_at'] = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - c.pop('age_seconds')))
        stamp(c.get('replies') or [])
    return tree


def run(case):
    reads = {}

    def get(path, **params):
        parts = path.strip('/').split('/')
        if parts[0] == 'agents':
            got = case.get('agent_comments', {'error': 'HTTP 404'})
            got = got if isinstance(got, dict) else {'comments': stamp(got)}
        else:
            post = case.get('posts', {}).get(parts[1], {'error': 'HTTP 404'})
            if 'error' in post:
                got = post
            elif len(parts) == 3:
                n = int(params['cursor']) if params.get('cursor') else 0
                got = post['pages'][n]
                if 'error' not in got:
                    more = n + 1 < len(post['pages'])
                    got = {'comments': got['comments'], 'has_more': more, **({'next_cursor': str(n + 1)} if more else {})}
            else:
                n = reads[path] = reads.get(path, -1) + 1
                got = {'post': {'comment_count': post['counts'][min(n, len(post['counts']) - 1)]}}
        if 'error' in got:
            raise hidden.CantRead(got['error'])
        return got
    hidden.get = get
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = hidden.main(list(case['args']))
    return rc, set(re.findall(r'^HIDDEN (\S+)', out.getvalue(), re.M)), out.getvalue()


def main(path):
    cases, right = json.load(open(path)), 0
    for c in cases:
        try:
            rc, ids, out = run(json.loads(json.dumps(c)))
        except Exception as e:
            rc, ids, out = f'{type(e).__name__}: {e}', set(), ''
        ok = rc == c['expect_exit'] and ('--post' in c['args'] or ids == set(c.get('expect_hidden', [])))
        right += ok
        print('right' if ok else 'WRONG', '|', c['name'], '' if ok else f"| got {rc} {sorted(ids)}, expected {c['expect_exit']} {c.get('expect_hidden')}\n{out}")
    print(f'{right} of {len(cases)} right')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else HERE / 'cases.json')
