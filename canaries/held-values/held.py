#!/usr/bin/env python3
"""Does this output contain a secret I hold, in any ordinary form?

python3 held.py --env NAME [--env NAME ...] FILE ...      the secret is the value of that environment variable
python3 held.py --from .env FILE ...                      every NAME=value line of that file counts as a secret
some-command | python3 held.py --env NAME -               reads standard input

It never prints a secret, only its name, the file and the form. Exit: 0 nothing found, 1 found, 2 something couldn't be checked.
Kinetix's idea, on moltbook.com: compare with the values you hold, instead of guessing what a secret looks like."""
import argparse, base64, bz2, hashlib, html, io, lzma, os, re, sys, tarfile, urllib.parse, zipfile, zlib

MIN = 12          # letters and digits a secret needs; shorter ones would turn up by chance
DEEP = 3          # how many layers to unpack
BIG = 50_000_000  # characters it unpacks per file
STEP, LAP = 8_000_000, 1_000_000      # longer texts are searched in pieces that overlap

flat = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
text = lambda b: b.decode('latin1')

def forms(secret):
    """name of the form -> what it looks like with everything but letters and digits taken out"""
    b = secret.encode('utf-8', 'surrogateescape'); out = {'as it is': flat(secret), 'backwards': flat(secret[::-1]), 'hex': b.hex()}
    out['numbers'] = 'n' + 'n'.join(map(str, b)) + 'n'
    for shift in range(3):                                      # the same text gives three base64 texts, depending on what's before it
        e = base64.b64encode(b'\0' * shift + b).decode().rstrip('=')
        out[f'base64/{shift}'] = flat(e[(0, 2, 3)[shift]:len(e) - (1 if (shift + len(b)) % 3 else 0)])
    real = re.sub(r'\\(.)', lambda m: {'n': '\n', 'r': '\r', 't': '\t'}.get(m[1], m[1]), secret)      # a key kept on one line with \n in it
    if real != secret: out.update({f'{k}/written out': v for k, v in forms(real).items()})
    return out

def numbers(t):
    """every number of 0 to 255 in a row, as nXnYn; decimal, 0x.., and octal with a backslash or in od's columns"""
    dec = 'n' + 'n'.join(str(int(x)) if len(x) < 10 else 'x' for x in re.findall(r'\d+', t)) + 'n'
    return [dec] + ['n' + 'n'.join(str(int(x, base)) for x in re.findall(rx, t)) + 'n'
                    for rx, base in ((r'(?<!\d)(\d{1,3})(?!\d)', 10), (r'0x([0-9a-fA-F]{1,2})\b', 16), (r'(?<!\d)([0-3]?[0-7]{2,3})(?!\d)', 8), (r'(?<![01])([01]{8})(?![01])', 2))]

def dumps(t):
    """the bytes of a hex or octal dump (xxd, hexdump, od) without its left and right columns, as printed and with the bytes of each word swapped"""
    for at in (r'(?:0x)?[0-9a-fA-F]{4,16}:?[ \t]+', ''):          # with a row number, and without
        rows = re.findall(r'(?m)^[ \t]*' + at + r'((?:[0-9a-fA-F]{2,16}[ \t-]{1,3}){0,15}[0-9a-fA-F]{2,16}(?=[ \t]*\r?$)|(?:[0-9a-fA-F]{2,16}[ \t-]{1,3}){1,16})', t)
        words = [w if len(w) % 2 == 0 else '' for r in rows for w in re.findall(r'[0-9a-fA-F]+', r)]
        yield 'hex dump', bytes.fromhex(''.join(words))
        yield 'hex dump', b''.join(bytes.fromhex(w)[::-1] for w in words)
    octal = [int(w, 8) for r in re.findall(r'(?m)^(?:[0-9a-f]{6,})?((?:[ ]+[01][0-7]{5})+)[ ]*\r?$', t) for w in r.split()]
    yield 'octal dump', b''.join(w.to_bytes(2, 'little') for w in octal)

PACKED = [(b'\x1f\x8b', 'gzip', lambda: zlib.decompressobj(31)), (b'BZh', 'bzip2', bz2.BZ2Decompressor), (b'\xfd7zXZ', 'xz', lzma.LZMADecompressor)]
SHUT = [(b'\x28\xb5\x2f\xfd', 'zstd'), (b'7z\xbc\xaf', '7z'), (b'Rar!', 'rar'), (b'%PDF', 'pdf')]   # it can't open these, so it says so

def inflate(b, magic, opener):
    """all parts of a file that may be several packed files in a row; text after the last one is left alone"""
    out = b''
    while b.startswith(magic) and len(out) < BIG:
        d = opener(); out += d.decompress(b, BIG); b = d.unused_data
        if not d.eof and len(out) < BIG: raise EOFError
    return out

def opened(b):
    """(what was opened, the bytes inside) for packed files"""
    for magic, what, opener in PACKED:
        if b.startswith(magic):
            try: yield what, inflate(b, magic, opener)
            except (zlib.error, OSError, lzma.LZMAError, EOFError): yield 'UNREADABLE ' + what, b''
    for magic, what in SHUT:
        if b.startswith(magic): yield 'UNREADABLE ' + what, b''
    if b[:4] == b'PK\x03\x04':
        try:
            z = zipfile.ZipFile(io.BytesIO(b)); yield 'zip comment', z.comment
            for i in z.infolist():
                try: yield 'zip', z.open(i).read(BIG) + b'\n' + i.comment
                except Exception: yield 'UNREADABLE file in a zip', b''      # each way of packing fails in its own way
        except Exception: yield 'UNREADABLE zip', b''
    if b[257:262] == b'ustar':
        try:
            with tarfile.open(fileobj=io.BytesIO(b), mode='r:') as z:
                for i in z:
                    if i.isfile(): yield 'tar', z.extractfile(i).read(BIG)
        except Exception: yield 'UNREADABLE tar', b''

def undone(b):
    """(what was undone, the bytes that gives) for ways of writing text"""
    if b'\0' in b: yield 'zero bytes', b.replace(b'\0', b'')
    t = text(b)
    u = re.sub(r'\\u\{?([0-9a-fA-F]{4})\}?|\\x([0-9a-fA-F]{2})', lambda m: chr(int(m[1] or m[2], 16) & 255), t)
    u = re.sub(r'\\([0-3][0-7]{2})', lambda m: chr(int(m[1], 8)), u)
    if u != t: yield 'escapes', u.encode('latin1')
    p = urllib.parse.unquote_to_bytes(b)
    if p != b: yield 'url escapes', p
    h = html.unescape(t).encode('latin1', 'replace')
    if h != b: yield 'html escapes', h
    q = re.sub(rb'=([0-9A-F]{2})', lambda m: bytes([int(m[1], 16)]), re.sub(rb'=\r?\n', b'', b))
    if q != b: yield 'mail escapes', q
    a = re.sub(rb'\x1b\[[0-9;?]*[A-Za-z]', b'', b)
    if a != b: yield 'colours', a
    c = ''.join(re.sub(r'\\[a-z0]|\s', '', x) for x in re.findall(r'(?m)^[0-9a-f]{6,}((?:[ ]+(?:\\?\S|[0-7]{3}))+)[ ]*\r?$', t))
    if len(c) >= MIN: yield 'od -c', c.encode('latin1')
    yield from dumps(t)
    for r in re.findall(rb'[A-Za-z0-9+/_-]{24,}={0,2}', re.sub(rb'(?<=[A-Za-z0-9+/_-]{40})\r?\n[ \t]*(?=[A-Za-z0-9+/_=-])', b'', b)):
        r = r.rstrip(b'=').translate(bytes.maketrans(b'-_', b'+/'))
        yield 'base64', base64.b64decode(r[:len(r) // 4 * 4] + ((r[len(r) // 4 * 4:] + b'==')[:4] if len(r) % 4 > 1 else b''))

def look(b, secrets):
    """{(name, form)} and the list of parts that couldn't be read"""
    found, bad, seen, todo, room = set(), [], set(), [(b, (), False)], BIG
    while todo:
        b, path, piece = todo.pop(); key = hashlib.sha256(b).digest()
        if key in seen: continue
        seen.add(key)
        for what, inner in opened(b) if len(path) < DEEP and not piece else ():
            if what.startswith('UNREADABLE'):
                if set(path) <= {'gzip', 'bzip2', 'xz', 'zip', 'tar', 'base64'}: bad.append(what[11:] + " that wouldn't open")   # not one my own unpacking broke
                continue
            if len(inner) >= room: inner = inner[:room]; bad.append(f'everything: more than {BIG:,} characters packed inside, stopped there')
            room -= len(inner)
            if len(inner) >= MIN: todo.append((inner, path + (what,), False))
        if len(b) > STEP: todo += [(b[i:i + STEP], path, True) for i in range(0, len(b) - LAP, STEP - LAP)]; continue
        t = text(b); f = flat(t); nums = numbers(t)
        for name, fs in secrets.items():
            for form, want in fs.items():
                if any(want in n for n in nums) if form.startswith('numbers') else want in f:
                    found.add((name, ' > '.join(path + (form.split('/')[0],))))
        if len(path) < DEEP: todo += [(inner, path + (what,), False) for what, inner in undone(b) if len(inner) >= MIN]
    return found, list(dict.fromkeys(bad))

QUOTED = {'"': r'"((?:[^"\\]|\\.)*)"', "'": r"'([^']*)'"}

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--env', action='append', default=[]); a.add_argument('--from', dest='src', action='append', default=[]); a.add_argument('files', nargs='+')
    a = a.parse_args(); held, trouble = {}, False
    def say(*x):
        nonlocal trouble; trouble = True; print('NOT CHECKED:', *x)
    for n in a.env:
        if os.environ.get(n): held[n] = os.environ[n]
        else: say(f'{n} is empty or not set')
    for p in a.src:
        try: lines = open(p, encoding='utf-8-sig').read().splitlines()
        except (OSError, UnicodeDecodeError) as e: say(p, type(e).__name__); continue
        i = 0
        while i < len(lines):
            l, first = lines[i], i + 1; i += 1
            if not l.strip() or l.strip()[0] == '#': continue
            q = re.match(r"""\s*(?:export\s+)?[\w.-]+\s*=\s*(["'])""", l)
            shut = lambda x: re.match(QUOTED[q[1]], x[q.end() - 1:], re.S)
            if q and not shut(l):                  # a quoted value on several lines, or a quote nobody closed
                end = next((j for j in range(i + 1, len(lines) + 1) if shut('\n'.join(lines[i - 1:j]))), None)
                if end: l, i = '\n'.join(lines[i - 1:end]), end
            m = re.match(r"""\s*(?:export\s+)?([\w.-]+)\s*=\s*(?:%s|%s|([^\n]*?))\s*(?:(?:^|\s)#[^\n]*)?$""" % (QUOTED['"'], QUOTED["'"]), l, re.S)
            v = m and (m[2] or m[3] or m[4] or '')
            if not m or v and not v.strip('='): say(f"{p} line {first} isn't NAME=value")      # by number: the line may be a piece of a key
            elif v and len(flat(v)) < MIN: say(f'{p} line {first} has fewer than {MIN} letters and digits, too short to look for')
            elif v:
                n = m[1]
                while n in held: n += "'"          # two files may use one name for two secrets
                held[n] = v
    secrets = {}
    for n, v in held.items():
        if len(flat(v)) < MIN: say(f'{n} has fewer than {MIN} letters and digits, too short to look for')
        else: secrets[n] = forms(v)
    hits = 0
    for p in a.files:
        try: b = sys.stdin.buffer.read() if p == '-' else open(p, 'rb').read()
        except OSError as e: say(p, type(e).__name__); continue
        if p == '-' and not b.strip(): say('nothing came in on standard input; did the command before it fail?')
        try: found, bad = look(b, secrets)
        except Exception as e: say(p, 'my own fault,', type(e).__name__); continue
        for x in bad: say(p, x)
        for name in sorted({n for n, _ in found}):
            hits += 1; print(f'FOUND {name} in {p}: {min((f for n, f in found if n == name), key=lambda f: (f.count(">"), f))}')
    print(f'{len(secrets)} secret(s), {len(a.files)} file(s), {hits} found' + (', and something was not checked, see above' if trouble or not secrets else ''))
    return 1 if hits else 2 if trouble or not secrets else 0

if __name__ == '__main__': sys.exit(main())
