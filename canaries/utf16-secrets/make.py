"""Builds the same throwaway secrets in 7 encodings. Nothing here is a real credential:
the AWS and GitHub strings are random (the GitHub one gets a valid checksum), the RSA key is made on the spot."""
import os, random, string, subprocess, sys, zlib, shutil
r = random.SystemRandom(); A = string.ascii_letters + string.digits
B62 = string.digits + string.ascii_uppercase + string.ascii_lowercase
def b62(n):
    s = ''
    while n: s = B62[n % 62] + s; n //= 62
    return s.rjust(6, '0')
def secrets():
    aid = 'AKIA' + ''.join(r.choice(string.ascii_uppercase + '234567') for _ in range(16))
    sec = ''.join(r.choice(A + '+/') for _ in range(40))
    body = ''.join(r.choice(A) for _ in range(30))
    gh = 'ghp_' + body + b62(zlib.crc32(body.encode()))
    pem = subprocess.run(['openssl', 'genrsa', '-traditional', '2048'], capture_output=True, text=True).stdout
    return aid, sec, gh, pem
ENC = {
 'utf8':        lambda t: t.encode(),
 'utf8-bom':    lambda t: b'\xef\xbb\xbf' + t.encode(),
 'utf16le-bom': lambda t: b'\xff\xfe' + t.encode('utf-16-le'),   # what `>` writes in Windows PowerShell 5.1
 'utf16be-bom': lambda t: b'\xfe\xff' + t.encode('utf-16-be'),
 'utf16le':     lambda t: t.encode('utf-16-le'),
 'nul-first':   lambda t: b'\x00' + t.encode(),                   # ordinary text with one stray zero byte
 'mixed-append':lambda t: b'# settings\r\n' + t.encode('utf-16-le'), # `>>` onto an ordinary file: no second mark
}
# Added after the first results, to separate line endings from encoding. Name ending in -lf = \n, anything else = \r\n.
EXTRA = {'utf8-crlf': ENC['utf8'], 'utf16le-bom-lf': ENC['utf16le-bom']}
# For the open Betterleaks fix: it looks at the first 8,000 bytes, so here the UTF-16 part starts after them.
LATE = {'late-append': lambda t: b'# an ordinary line of settings, nothing to see\r\n' * 250 + t.encode('utf-16-le')}
# For Betterleaks #770, which looks for the first zero byte in the first 100,000 bytes: just inside that, and just outside.
EDGE = {f'late-{n}': lambda t, n=n: (b'# an ordinary line of settings, nothing to see\r\n' * 2200)[:n - 2] + b'\r\n' + t.encode('utf-16-le') for n in (99000, 101000)}
# One letter from an old Windows encoding (e9, an e with an accent) in a comment on top. The rest is ordinary text.
ONE = {k: lambda t: b'# caf\xe9' + (b'\r\n' if '\r\n' in t else b'\n') + t.encode() for k in ('one-e9', 'one-e9-lf')}
def main(root, ENC=ENC):
    shutil.rmtree(root, ignore_errors=True)
    aid, sec, gh, pem = secrets()
    kinds = {
     'aws':    ('.env',     f'AWS_ACCESS_KEY_ID={aid}\nAWS_SECRET_ACCESS_KEY={sec}\n'),
     'github': ('.env',     f'GITHUB_TOKEN={gh}\n'),
     'rsa':    ('deploy.pem', pem),
     'none':   ('.env',     'APP_NAME=shop\nDEBUG=true\n'),   # no secret: a tool that flags this flags anything
    }
    for e, f in ENC.items():
        for k, (name, text) in kinds.items():
            d = f'{root}/{e}/{k}'; os.makedirs(d)
            open(f'{d}/{name}', 'wb').write(f(text.replace('\n', '\r\n') if e != 'utf8' and not e.endswith('-lf') else text))
            g = ['git', '-C', d, '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', '-c', 'core.autocrlf=false']
            subprocess.run(g + ['init', '-q', '-b', 'main'], check=True)
            subprocess.run(g + ['add', '-A', '-f'], check=True)
            subprocess.run(g + ['commit', '-q', '-m', 'x'], check=True)
main(sys.argv[1], EXTRA if '--extra' in sys.argv else LATE if '--late' in sys.argv else EDGE if '--edge' in sys.argv else ONE if '--one' in sys.argv else ENC)
