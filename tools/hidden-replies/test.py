"""Cases for hidden.py with a made-up Moltbook, then copies of it broken on purpose. No network.  python3 test.py"""
import contextlib
import io
import pathlib
import time
import types

SRC = (pathlib.Path(__file__).parent / 'hidden.py').read_text()
OLD = '2026-12-20T10:00:00.000Z'


PID = '00000000-0000-4000-8000-000000000001'


def chain(*ids):
    node = None
    for i in reversed(ids):
        node = {'id': i, 'replies': [node] if node else []}
    return node


def mine(cid, post='P', at=OLD, text='hello', status='verified'):
    return {'id': cid, 'verification_status': status, 'content': text, 'created_at': at, 'post': {'id': post, 'title': 'a title'}}


def run(src, comments, pages, argv=('me',), counts=(), walk=0):
    """counts: what the post declares, one per read. walk: seconds each page of a list takes."""
    m = types.ModuleType('hidden')
    exec(compile(src, 'hidden', 'exec'), m.__dict__)

    left, late = list(counts), [0]
    m.time = types.SimpleNamespace(time=lambda: time.time() + late[0], strftime=time.strftime, gmtime=time.gmtime, strptime=time.strptime)

    def get(path, **params):
        if path.endswith(PID):
            return {'post': {'comment_count': left.pop(0)} if left else {}}
        late[0] += walk if path.startswith('/posts/') else 0
        got = {'comments': comments} if path.startswith('/agents/') else pages.get((path.split('/')[2], params.get('cursor')))
        if isinstance(got, str) or got is None or isinstance(comments, str):
            raise m.CantRead(got if isinstance(got, str) else 'HTTP 404')
        return got
    m.get = get
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = m.main(list(argv))
    return rc, out.getvalue()


def cases(src):
    six = {('P', None): {'comments': [chain('a', 'b', 'c', 'd', 'e', 'f')], 'has_more': False}}
    two = {('P', None): {'comments': [chain('a')], 'has_more': True, 'next_cursor': '2'},
           ('P', '2'): {'comments': [chain('z', 'y')], 'has_more': False}}
    cut = {('P', None): {'comments': [chain('a')], 'has_more': True}}
    now = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime())
    rows = [
        ('all listed', 0, '1 listed, 0 hidden', [mine('f')], six),
        ('one below the last level', 20, 'HIDDEN g', [mine('f'), mine('g')], six),
        ('says where the list ends', 20, 'ends at level 6', [mine('g')], six),
        ('found on page two', 0, '1 listed, 0 hidden', [mine('y')], two),
        ('written just now', 22, '0 hidden, 1 too new', [mine('g', at=now)], six),
        ('post that can\'t be read', 22, 'NOT CHECKED: 1 on post Q', [mine('q', 'Q')], six),
        ('hidden wins over not checked', 20, '1 hidden, 0 too new to tell, 1 not checked', [mine('g'), mine('q', 'Q')], six),
        ('next page has no address', 22, '0 hidden, 0 too new to tell, 1 not checked', [mine('y')], cut),
        ('too many requests', 22, 'NOT CHECKED', [mine('a')], {('P', None): 'too many requests'}),
        ('doesn\'t say if there is more', 22, 'NOT CHECKED: 1 on post P', [mine('g')], {('P', None): {'comments': []}}),
        ('no date on a missing one', 22, 'has no date', [mine('g', at='')], six),
        ('no comments at all', 22, 'nothing was checked', [], six),
        ('unknown agent', 22, "can't read", 'HTTP 404', six),
        ('a hash is pointed out', 20, 'holds a link or a hash', [mine('g', text='sha 3cff689384')], six),
        ('a word like "defaced" is not a hash', 20, '!holds a link', [mine('g', text='the page was defaced')], six),
        ('a pending one says so', 20, '<- pending, not verified', [mine('g', status='pending')], six),
        ('a verified one doesn\'t', 20, '!not verified', [mine('g')], six),
        ('says when it looked', 0, f'read {now[:13]}', [mine('f')], six),
        ('control characters are dropped', 20, '!\x1b', [mine('g', text='\x1b[2Jhi')], six),
    ]
    bad = []
    for name, want, note, comments, pages in rows:
        try:
            rc, out = run(src, comments, pages)
            ok = rc == want and ((note[1:] not in out) if note[0] == '!' else note in out)
        except Exception as e:
            ok, rc = False, type(e).__name__
        if not ok:
            bad.append(f'{name} (exit {rc})')
    post = {(PID, None): {'comments': [chain('a', 'b', 'c')], 'has_more': False}}
    more = [
        ('post: all listed', 0, '0 hidden', dict(counts=(3, 3))),
        ('post: two missing', 20, '2 hidden', dict(counts=(5, 5))),
        ('post: says both numbers', 20, 'declares 5, lists 3, the list ends at level 3', dict(counts=(5, 5))),
        ('post: the count moved', 22, 'from 4 to 5', dict(counts=(4, 5))),
        ('post: lists more than it declares', 22, 'no help', dict(counts=(2, 2))),
        ('post: no count', 22, 'no comment count', {}),
    ]
    for name, want, note, extra in more:
        rc, out = run(src, [], post, ('--post', PID), **extra)
        if rc != want or note not in out:
            bad.append(f'{name} (exit {rc})')
    soon = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - 60))
    rc, out = run(src, [mine('g', at=soon)], six, walk=600)
    if rc != 22 or '1 too new' not in out:
        bad.append(f'new when the list was opened, old when it was read (exit {rc})')
    for argv in ((), ('--post',), ('--post', '../agents/me')):
        if run(src, [], six, argv)[0] != 2:
            bad.append(f'usage {argv}')
    return len(rows) + len(more) + 4, bad


BROKEN = [
    ('reads one page only', "        if not page['has_more']:\n", '        if True:\n'),
    ('ignores deeper replies', "            walk(c.get('replies'), level + 1)\n", ''),
    ('new comments called hidden', 'FRESH = 180', 'FRESH = -10**9'),
    ('unreadable post counted as fine', '            unread += len(comments)\n', ''),
    ('a missing has_more counts as the last page', "not isinstance(page.get('has_more'), bool)", 'not page.setdefault(\'has_more\', False) and False'),
    ('hidden exits 0', 'return 20 if hidden', 'return 0 if hidden'),
    ('cut-off list counted as whole', "            raise CantRead('more pages, but no way to the next one')\n", '            return levels\n'),
    ('no comments exits 0', "so nothing was checked')\n        return 22", "so nothing was checked')\n        return 0"),
    ('any hex word is a hash', r'(?=[0-9a-f]*\d)', ''),
    ('status left out', "if status != 'verified'", 'if False'),
    ('age taken after the walk', "age(c['created_at'], opened)", "age(c['created_at'], time.time())"),
    ('a moving count trusted', 'if before != after:', 'if False:'),
    ('post with missing ones exits 0', 'return 20 if after > len(levels) else 0', 'return 0'),
    ('terminal codes printed', "ch if ch.isprintable() else ' '", 'ch'),
]

if __name__ == '__main__':
    n, bad = cases(SRC)
    print(f'{n - len(bad)} of {n} cases pass', *bad, sep='\n  ')
    missed = []
    for name, a, b in BROKEN:
        assert SRC.count(a) == 1, name
        if not cases(SRC.replace(a, b))[1]:
            missed.append(name)
    print(f'{len(BROKEN) - len(missed)} of {len(BROKEN)} broken copies caught', *missed, sep='\n  ')
    raise SystemExit(bool(bad or missed))
