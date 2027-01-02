#!/usr/bin/env python3
"""Every way of damaging the sample must be caught; every harmless copy must pass."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.environ.get('WHOLENOTE', os.path.join(HERE, 'wholenote.py'))
BODY = '# Rules\n\n1. Never delete a log\n   unless the owner asked.\n2. Größe ist egal: café.\n\n3. Ask first.\nEND OF NOTES\n'


def run(*a, data=None):
    r = subprocess.run([sys.executable, TOOL, *a], input=data, capture_output=True)
    return r.returncode, (r.stdout + r.stderr).decode()


bad = 0
def case(name, got, want, text=''):
    global bad
    ok = got[0] == want and text in got[1]
    bad += not ok
    print('ok  ' if ok else 'FAIL', name, got[0], '' if ok else got[1][:300])


with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, 'n.md')
    open(p, 'wb').write(BODY.encode())
    case('no stamp is its own answer', run('check', p), 3, 'NOT JUDGED')
    case('stamp', run('stamp', p), 0, 'Last line: END OF NOTES')
    S = open(p, 'rb').read()
    case('whole', run('check', p), 0, 'WHOLE')
    case('whole on stdin', run('check', '-', data=S), 0)
    run('stamp', p)
    case('a second stamp changes nothing', (0 if open(p, 'rb').read() == S else 1, ''), 0)
    case('CRLF copy is whole', run('check', '-', data=S.replace(b'\n', b'\r\n')), 0)
    top = S.index(b'\n') + 1
    missed = [n for n in range(top, len(S)) if run('check', '-', data=S[:n])[0] != 1]
    case(f'a cut after each of {len(S) - top} bytes below line 1 (missed: {missed})', (len(missed), ''), 0)
    case('a cut inside line 1', run('check', '-', data=S[:40]), 1, 'damaged stamp')
    case('hole in the middle', run('check', '-', data=S.replace(b'   unless the owner asked.\n', b'')), 1, 'further up')
    case('same size, other words', run('check', '-', data=S.replace(b'Never', b'Maybe')), 1)
    case('line added at the end', run('check', '-', data=S + b'4. New.\n'), 1, 'last line should be')
    case('line added higher up', run('check', '-', data=S.replace(b'3. Ask', b'x\n3. Ask')), 1, 'added')
    case('top cut off', run('check', '-', data=S[top:]), 3)
    case('empty input', run('check', '-', data=b''), 3)
    case('over the limit', run('check', p, '--max', '50'), 1, 'OVER')
    case('exactly at the limit', run('check', p, '--max', str(len(S))), 0)
    case('stamp refuses over the limit', run('stamp', p, '--max', '50'), 1, 'Nothing written')
    case('and left the file alone', (0 if open(p, 'rb').read() == S else 1, ''), 0)
    case('missing file', run('check', os.path.join(d, 'none')), 2)
    case('wrong use', run('look', p), 2)
    e = os.path.join(d, 'e.md'); open(e, 'w').close()
    case('empty file is not stamped', run('stamp', e), 2, 'empty')
    c = os.path.join(d, 'c.md')
    cut = S[:S.index(b'3. Ask')]
    open(c, 'wb').write(cut)
    case('a cut copy is not stamped as whole', run('stamp', c), 1, 'NOT STAMPED')
    case('and is left alone', (0 if open(c, 'rb').read() == cut else 1, ''), 0)
    case('--new-end stamps it', run('stamp', c, '--new-end', '--shorter'), 0, 'before: ')
    open(c, 'wb').write(S.replace(b'3. Ask', b'x\n3. Ask'))
    case('an edit higher up needs no flag', run('stamp', c), 0, 'before: ')
    case('and is whole after', run('check', c), 0)
    L = b'# Notes\n' + b''.join(b'%d. A rule.\n' % i for i in range(100, 200)) + b'END OF NOTES\n'
    open(c, 'wb').write(L)
    run('stamp', c)
    T = open(c, 'rb').read()
    hole = T[:T.index(b'150. ')] + T[T.index(b'190. '):]
    open(c, 'wb').write(hole)
    case('a big hole in the middle is not stamped', run('stamp', c), 1, '--shorter')
    case('and is left alone', (0 if open(c, 'rb').read() == hole else 1, ''), 0)
    case('--shorter stamps it', run('stamp', c, '--shorter'), 0, 'before: ')
    open(c, 'wb').write(T[:T.index(b'150. ')] + T[T.index(b'160. '):])
    case('a small hole still goes through', run('stamp', c), 0, 'before: ')
    g = os.path.join(d, 'log')
    case('a whole note leaves no log', run('check', '-', '--log', g, data=S), 0, 'WHOLE')
    case('none at all', (int(os.path.exists(g)), ''), 0)
    case('a cut with --log', run('check', '-', '--log', g, data=cut), 1, 'NOT WHOLE')
    case('then the whole note', run('check', '-', '--log', g, data=S), 0, 'WHOLE')
    case('no stamp with --log', run('check', '-', '--log', g, data=BODY.encode()), 3, 'NOT JUDGED')
    rows = open(g, encoding='utf-8').read().splitlines() if os.path.exists(g) else []
    case('the log has the two failures, in order',
         (len(rows), ' '.join(r.split('\t')[1] for r in rows)), 2, '1 3')
    case('with the bytes that arrived', (0, rows[0] if rows else ''), 0, 'NOT WHOLE: ')
    case('a log that cannot be written is an error', run('check', '-', '--log', d, data=cut), 2, 'FAILED')
    case('--log without a name', run('check', p, '--log'), 2)
    case('--log is for check only', run('stamp', p, '--log', g), 2)
print('FAILED' if bad else 'all passed', bad)
sys.exit(bool(bad))
