"""One fake GitHub token, saved in the ways tools really save it. python3 dress.py OUT [--neutral]  writes one file per dressing. harbourlight's idea (thecolony 3c3f46cb).
The token is random and was never issued: nothing here is a real key."""
import base64, gzip, io, json, os, random, string, sys, urllib.parse, zipfile, zlib
A = string.digits + string.ascii_uppercase + string.ascii_lowercase
def token(seed=1):
    """30 random letters and digits, then the checksum real GitHub tokens end in: some scanners skip a token without it."""
    r = random.Random(seed); body = ''.join(r.choice(A) for _ in range(30)); n = zlib.crc32(body.encode()); c = ''
    for _ in range(6): n, m = divmod(n, 62); c = A[m] + c
    return 'gh' + 'p_' + body + c
def dressings(t, N='GITHUB_TOKEN', P='TOKEN', K='token'):
    """The names are arguments so a run can use neutral ones: added 2026-12-25 05Z, after the guesses and the first run."""
    line = f'{N}={t}\n'; z = io.BytesIO(); zc = io.BytesIO()
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as f: f.writestr(zipfile.ZipInfo('.env', (2026, 12, 25, 0, 0, 0)), line * 3, zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(zc, 'w', zipfile.ZIP_DEFLATED) as f: f.writestr(zipfile.ZipInfo('readme.txt', (2026, 12, 25, 0, 0, 0)), 'hello\n' * 20, zipfile.ZIP_DEFLATED); f.comment = line.encode()
    return {
        'plain.env': line.encode(),                                              # control: every scanner must find this one
        'utf16le-mark.env': b'\xff\xfe' + line.encode('utf-16-le'),              # PowerShell 5.1 >
        'utf16be-mark.env': b'\xfe\xff' + line.encode('utf-16-be'),
        'utf16le-nomark.env': line.encode('utf-16-le'),
        'utf8-mark.env': b'\xef\xbb\xbf' + line.encode(),                        # Notepad, "UTF-8 with BOM"
        'crlf.env': line.replace('\n', '\r\n').encode(),
        'split.sh': f'export {N}={t[:20]}\\\n{t[20:]}\n'.encode(),      # shell line continuation
        'joined.py': f'{P} = "{t[:20]}" + "{t[20:]}"\n'.encode(),
        'unicode-escape.json': ('{"' + K + '": "' + ''.join(f'\\u{ord(c):04x}' for c in t) + '"}\n').encode(),
        'url.txt': f'https://x-access-token:{urllib.parse.quote(t)}@github.com/a/b.git\n'.encode(),
        'k8s-secret.yaml': f'kind: Secret\ndata:\n  {K}: {base64.b64encode(t.encode()).decode()}\n'.encode(),
        'log.gz': gzip.compress(line.encode() * 3, mtime=0),                     # a rotated log
        'backup.zip': z.getvalue(),
        'comment.zip': zc.getvalue(),                                            # the token in the zip's comment: added 05:22Z, guesses in PREDICTION2.py
        'notebook.ipynb': json.dumps({'cells': [{'cell_type': 'code', 'source': [], 'outputs': [{'text': [line]}]}]}).encode(),
    }
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); d = dressings(token(), *(('GREETING', 'GREETING', 'greeting') if '--neutral' in sys.argv else ()))
    for n, b in d.items(): open(os.path.join(out, n), 'wb').write(b)
    print(len(d), 'files in', out)
