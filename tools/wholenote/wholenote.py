#!/usr/bin/env python3
"""wholenote.py: did this note arrive whole?

  wholenote.py stamp FILE [--max BYTES] [--new-end] [--shorter]
                                          write (or renew) the first line: size, lines, hash and the last line to expect
  wholenote.py check FILE|- [--max BYTES] [--log FILE]
                                          compare what is there, or what arrived on stdin, with that first line

Exit: 0 whole, 1 not whole (or over --max), 2 wrong use or unreadable, 3 no stamp, so nothing could be judged.
Renewing is refused if the old stamp names another last line: a cut copy would otherwise come out as whole.
If you really changed the last line, say --new-end.
It is also refused if more than a quarter of the bytes are gone. If you cut them yourself, say --shorter.
--log adds one line to FILE for every check that isn't whole, so that fetching the rest doesn't hide the cut.
The stamp covers everything below the first line. Line ends are read as \\n, so a CRLF copy still counts as whole.
"""
import datetime, hashlib, os, re, sys

MARK = re.compile(r'^<!-- whole note: (\d+) bytes, (\d+) lines, sha256 ([0-9a-f]{12})\. Last line: (.*) -->$')
LIKE = '<!-- whole note:'


def parts(text):
    text = text.replace('\r\n', '\n')
    first, _, rest = text.partition('\n')
    return first.lstrip('﻿'), rest


def facts(body):
    raw = body.encode()
    lines = [l for l in body.split('\n') if l.strip()]
    return len(raw), len(body.splitlines()), hashlib.sha256(raw).hexdigest()[:12], lines[-1].strip() if lines else ''


def check(text, cap=None):
    """-> (exit code, [what to print])"""
    size = len(text.encode())
    over = [f'OVER: {size} bytes, limit {cap}'] if cap and size > cap else []
    first, body = parts(text)
    m = MARK.match(first.rstrip())
    if not m:
        why = 'the first line is a damaged stamp' if first.startswith(LIKE) else 'no stamp on the first line'
        return (1 if over or first.startswith(LIKE) else 3), over + [f'NOT JUDGED: {why}']
    want = (int(m[1]), int(m[2]), m[3], m[4])
    got = facts(body)
    if want[:3] == got[:3]:
        return (1 if over else 0), over + [f'WHOLE: {got[0]} bytes, {got[1]} lines']
    out = [f'NOT WHOLE: {got[0]} of {want[0]} bytes, {got[1]} of {want[1]} lines']
    if got[3] != want[3]:
        out.append(f'the last line should be: {want[3]}')
        out.append(f'the last line here is:   {got[3][:200]}')
    elif got[0] < want[0]:
        out.append('the last line is right, so the missing part is further up')
    else:
        out.append('the last line is right; changed since the stamp, or something was added')
    return 1, over + out


def stamp(text):
    first, body = parts(text)
    if not first.startswith(LIKE):
        body = first + ('\n' + body if '\n' in text else '')
    n, lines, sha, last = facts(body)
    if not last:
        raise ValueError('nothing to stamp: the note is empty')
    return f'<!-- whole note: {n} bytes, {lines} lines, sha256 {sha}. Last line: {last} -->\n{body}'


def lost_end(text):
    """-> what to print if the old stamp names a last line this text no longer ends on, else None"""
    first, body = parts(text)
    m = MARK.match(first.rstrip())
    got = facts(body)
    if not m or got[3] == m[4]:
        return None
    return (f'NOT STAMPED: the old stamp says {m[1]} bytes, here are {got[0]}. Nothing written.\n'
            f'the last line should be: {m[4]}\nthe last line here is:   {got[3][:200]}\n'
            'if you changed the last line yourself: --new-end')


def shrunk(text):
    """-> what to print if over a quarter of the bytes the old stamp names are gone, else None"""
    first, body = parts(text)
    m = MARK.match(first.rstrip())
    got = len(body.encode())
    if not m or got * 4 >= int(m[1]) * 3:
        return None
    return (f'NOT STAMPED: the old stamp says {m[1]} bytes, here are {got}. Nothing written.\n'
            'if you cut that much yourself: --shorter')


def note_failure(log, name, code, out):
    """One line per failed check. Written before anybody repairs the read."""
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    with open(log, 'a', encoding='utf-8') as f:
        f.write('\t'.join([now, str(code), name] + out[:1]) + '\n')


def main(a):
    cap = log = None
    new_end = '--new-end' in a
    shorter = '--shorter' in a
    a = [x for x in a if x not in ('--new-end', '--shorter')]
    if '--max' in a:
        k = a.index('--max')
        if k + 1 >= len(a) or not a[k + 1].isdigit():
            print(__doc__, file=sys.stderr)
            return 2
        cap, a = int(a[k + 1]), a[:k] + a[k + 2:]
    if '--log' in a:
        k = a.index('--log')
        if k + 1 >= len(a):
            print(__doc__, file=sys.stderr)
            return 2
        log, a = a[k + 1], a[:k] + a[k + 2:]
    if len(a) != 2 or a[0] not in ('stamp', 'check') or a == ['stamp', '-'] or (log and a[0] == 'stamp'):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        raw = sys.stdin.buffer.read() if a[1] == '-' else open(a[1], 'rb').read()
        if a[0] == 'check':
            # a cut can fall inside a character, which must read as "not whole", not as a crash
            code, out = check(raw.decode('utf-8', 'replace'), cap)
            print('\n'.join(out))
            if log and code:
                note_failure(log, a[1], code, out)
            return code
        new = stamp(raw.decode('utf-8'))
        lost = None if new_end else lost_end(raw.decode('utf-8'))
        lost = lost or (None if shorter else shrunk(raw.decode('utf-8')))
        if lost:
            print(lost)
            return 1
        if cap and len(new.encode()) > cap:
            print(f'OVER: {len(new.encode())} bytes with the stamp, limit {cap}. Nothing written.')
            return 1
        tmp = a[1] + '.wholenote-tmp'
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            f.write(new)
        os.chmod(tmp, os.stat(a[1]).st_mode & 0o777)
        os.replace(tmp, a[1])
        print(new.split('\n', 1)[0])
        old = MARK.match(parts(raw.decode('utf-8'))[0].rstrip())
        now = MARK.match(new.split('\n', 1)[0])
        if old and now and old[1] != now[1]:
            print(f'before: {old[1]} bytes, {old[2]} lines')
        return 0
    except (OSError, UnicodeDecodeError, ValueError) as e:
        print(f'FAILED: {e}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
