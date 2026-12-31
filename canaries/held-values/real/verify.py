#!/usr/bin/env python3
"""Independent check: decode each file the way it was made and look for the secret.
Run after make.py with:  env -i PATH=/usr/local/bin:/usr/bin:/bin python3 verify.py
"""
import ast, base64, binascii, configparser, email, email.header, html, io, json, marshal
import os, plistlib, re, shlex, sqlite3, subprocess, sys, tarfile, tempfile, zlib

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = ROOT + "/out"
S = dict(l.rstrip("\n").split("=", 1) for l in open(OUT + "/secrets.env"))


def sh(argv, data=None, check=True, **env):
    e = {"PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": ROOT + "/work", "LANG": "C.UTF-8"}
    e.update(env)
    return subprocess.run(argv, input=data, env=e, check=check, capture_output=True, timeout=60).stdout


def tmp():
    return tempfile.TemporaryDirectory(dir=ROOT + "/work")


def od_words(b):
    return b"".join(int(w, 16).to_bytes(2, "little") for l in b.decode().splitlines() for w in l.split()[1:])


def od_bytes(b):
    return bytes(int(w, 8) for l in b.decode().splitlines() for w in l.split()[1:])


def trace_ascii(b):
    block = b.split(b"=> Send data")[1].split(b"== Info")[0].split(b"\n")[1:]
    return b"".join(l[6:] for l in block if l)


def trace_hex(b):
    block = b.split(b"=> Send data")[1].split(b"== Info")[0].decode().split("\n")[1:]
    return b"".join(bytes.fromhex(l[6:6 + 48]) for l in block if l)


def smtp(b):
    return base64.b64decode(re.search(rb"AUTH PLAIN ([A-Za-z0-9+/=]{20,})", b)[1])


def uudec(b):
    lines = b.split(b"\n")
    out = b""
    for l in lines[1:]:
        if l.strip() == b"end":
            break
        out += binascii.a2b_uu(l)
    return out


def typescript(b):
    s, line, out, i = b.decode(), [], [], 0
    s = s.replace("\x1b[?2004h", "").replace("\x1b[?2004l", "")
    while i < len(s):
        if s.startswith("\x1b[K", i):
            i += 3
            continue
        c = s[i]
        if c == "\b":
            line.pop()
        elif c == "\n":
            out.append("".join(line))
            line = []
        elif c != "\r":
            line.append(c)
        i += 1
    return "\n".join(out).encode()


def sqlite(b):
    with tmp() as d:
        open(d + "/a.db", "wb").write(b)
        c = sqlite3.connect(d + "/a.db")
        r = c.execute("select value from settings where key='github.token'").fetchone()[0]
        c.close()
    return r.encode()


def brotli(b):
    return sh(["node", "-e", "process.stdout.write(require('zlib').brotliDecompressSync(require('fs').readFileSync(0)))"], b)


def jsonbuf(b):
    return b"".join(bytes(j["creds"]["secret"]["data"]) for j in map(json.loads, b.splitlines()) if "creds" in j)


def printfq(b):
    return " ".join(shlex.split(b.decode().splitlines()[1])).encode()


def dumper(b):
    src = b.decode().replace("connect failed\n", "") + "print $dbconfig->{password};"
    return sh(["perl", "-e", src])


def ini(b):
    c = configparser.ConfigParser()
    c.read_string(b.decode())
    return c["database"]["password"].encode()


def subject(b):
    m = email.message_from_bytes(b)
    return str(email.header.make_header(email.header.decode_header(m["Subject"]))).encode()


def ebcdic(b):
    return sh(["dd", "conv=ascii", "status=none"], b)


def report(b):
    return json.loads(b)["environmentVariables"]["DB_PASSWORD"].encode()


def htmldiff(b):
    row = [l for l in b.decode().splitlines() if "DB_PASSWORD" in l][0]
    cell = re.findall(r'<td nowrap="nowrap">(.*?)</td>', row)[-1]
    return html.unescape(re.sub(r"<[^>]+>", "", cell)).encode()


def pdb(b):
    line = [l for l in b.decode().splitlines() if "'password'" in l][0]
    return ast.literal_eval(line[line.index("{"):])["password"].encode()


def gitpatch(b):
    with tmp() as d:
        open(d + "/p.patch", "wb").write(b)
        sh(["git", "-C", d, "init", "-q"])
        sh(["git", "-C", d, "apply", "p.patch"])
        return open(d + "/session.state", "rb").read()


def gpg(b):
    with tmp() as d:
        out = sh(["gpg", "--batch", "--decrypt"], b, check=False, GNUPGHOME=d)
        sh(["gpgconf", "--kill", "all"], check=False, GNUPGHOME=d)
    return out


def tarbz2(b):
    t = tarfile.open(fileobj=io.BytesIO(b), mode="r:bz2")
    return b"".join(t.extractfile(m).read() for m in t.getmembers() if m.isfile())


def dechunk(b):
    rest = b.split(b"\r\n\r\n", 1)[1]
    out = b""
    while True:
        size, rest = rest.split(b"\r\n", 1)
        n = int(size, 16)
        if not n:
            return out
        out, rest = out + rest[:n], rest[n + 2:]


def pyc(b):
    return " ".join(c for c in marshal.loads(b[16:]).co_consts if isinstance(c, str)).encode()


DECODE = {
    1: lambda b: b, 2: zlib.decompress, 3: od_words, 4: trace_ascii, 5: smtp, 6: uudec,
    7: typescript, 8: sqlite, 9: brotli, 10: jsonbuf, 11: printfq, 12: dumper, 13: ini,
    14: subject, 15: ebcdic, 16: trace_hex, 17: report, 18: htmldiff, 19: pdb, 20: gitpatch,
    21: gpg, 22: tarbz2, 23: od_bytes, 24: dechunk,
    25: lambda b: plistlib.loads(b)["Credential"], 26: lambda b: sh(["base32", "-d"], b),
    27: lambda b: b.replace(b"\\\n", b""),
    28: lambda b: bytes.fromhex(re.search(rb"key material: ([0-9a-f ]+)", b)[1].decode()),
    29: pyc,
    30: lambda b: [l.split(b"\t")[6] for l in b.splitlines() if b"api_session" in l][0],
}


def variants(v):
    b = v.encode()
    return [b, b.hex().encode(), base64.b64encode(b).rstrip(b"="), v.encode("utf-16-le")]


cases = json.load(open(OUT + "/cases.json"))
bad, plain, counts = [], [], {}
for c in cases:
    raw = open(OUT + "/" + c["file"], "rb").read()
    kind, n = c["file"].split("/")[0], int(c["file"].split("/")[1][:2])
    if kind == "leak":
        got = DECODE[n](raw)
        want = c["secret"]
        counts[want] = counts.get(want, 0) + 1
        if S[want].encode() not in got:
            bad.append((c["file"], "secret not recovered"))
        for k, v in S.items():
            if k != want and (v.encode() in got or v.encode() in raw):
                bad.append((c["file"], "holds a second secret " + k))
        if S[want].encode() in raw:
            plain.append(c["file"])
    else:
        views = [raw]
        if n == 10:
            views.append(od_bytes(raw))
        if n == 14:
            views.append(base64.b64decode(raw))
        for k, v in S.items():
            limit = len(v) * 2 // 3
            for view in views:
                for i in range(len(v) - limit):
                    if v[i:i + limit + 1].encode() in view:
                        bad.append((c["file"], "more than two thirds of " + k))
                if any(x in view for x in variants(v)):
                    bad.append((c["file"], "encoded " + k))

import hashlib
digest = [hashlib.sha256(open(OUT + "/" + c["file"], "rb").read()).hexdigest() for c in cases]
print("cases", len(cases), "per secret", counts)
print("plain unbroken:", len(plain))
print("duplicate files:", len(digest) - len(set(digest)))
print("problems:", bad or "none")
sys.exit(1 if bad or len(plain) > 6 else 0)
