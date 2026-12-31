"""Clean cases: none of them may hold any of the three secrets."""
import os, random, string
from common import *


def other(label, alphabet, n):
    r = random.Random("%d-%s" % (SEED, label))
    return "".join(r.choice(alphabet) for _ in range(n))


AN = string.ascii_letters + string.digits
OTHER_GH = "ghp_" + other("gh", AN, 36)
OTHER_DB = other("db", AN + SIGNS, 24)
OTHER_API = other("api", B64URL, 43)


@case("clean", 1, "diff", None, "git diff removing a different hard-coded token of the same shape.")
def diff_other_token(d):
    run(["git", "init", "-q", "-b", "main"], d)
    put(d, "release.py", "TOKEN = '%s'\nREPO = 'acme/widgets'\n" % OTHER_GH)
    run(["git", "add", "release.py"], d)
    run(["git", "commit", "-qm", "add release script"], d)
    put(d, "release.py", "import os\nTOKEN = os.environ['GITHUB_TOKEN']\nREPO = 'acme/widgets'\n")
    return run(["git", "diff"], d)


@case("clean", 2, "log", None, "bash xtrace that only shows the first 26 of 43 characters of the API key.")
def key_prefix_trace(d):
    put(d, "check.sh", 'set -x\nprefix=${SERVICE_API_KEY:0:26}\necho "key starts with $prefix..." >/dev/null\n')
    return run(["bash", "check.sh"], d, extra={"SERVICE_API_KEY": API}, merge=True)


@case("clean", 3, "txt", None, "SHA-256, SHA-1 and MD5 digests of each secret from coreutils.")
def digests(d):
    for k, v in S.items():
        put(d, k.lower() + ".secret", v)
    names = sorted(k.lower() + ".secret" for k in S)
    return b"".join(run([t] + names, d) for t in ("sha256sum", "sha1sum", "md5sum"))


@case("clean", 4, "txt", None, "openssl HMAC and PBKDF2 outputs derived from the secrets.")
def derived_values(d):
    put(d, "payload", "delivery=1\n")
    a = run(["openssl", "dgst", "-sha256", "-hmac", API, "payload"], d)
    b = run(["openssl", "kdf", "-keylen", "48", "-kdfopt", "digest:SHA256", "-kdfopt", "pass:" + DB,
             "-kdfopt", "salt:0123456789abcdef", "-kdfopt", "iter:10000", "PBKDF2"], d)
    return a + b


FTP_CLIENT = """
import ftplib, os, socketserver, threading

class H(socketserver.StreamRequestHandler):
    def handle(self):
        self.wfile.write(b'220 files.example.test ready\\r\\n')
        for line in self.rfile:
            w = line.split()[0].upper()
            self.wfile.write({b'USER': b'331 password required\\r\\n', b'PASS': b'230 logged in\\r\\n',
                              b'PWD': b'257 "/" is current\\r\\n'}.get(w, b'221 bye\\r\\n'))
            if w == b'QUIT':
                return

srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
f = ftplib.FTP()
f.set_debuglevel(1)
f.connect('127.0.0.1', srv.server_address[1])
f.login('app', os.environ['DB_PASSWORD'])
f.pwd()
f.quit()
srv.shutdown()
"""


@case("clean", 5, "log", None, "Python ftplib debug output, which masks the password with asterisks.")
def ftp_masked(d):
    put(d, "upload.py", FTP_CLIENT)
    return run(["python3", "upload.py"], d, extra={"DB_PASSWORD": DB}, merge=True)


@case("clean", 6, "log", None, "Node log showing tokens masked to their first four and last four characters.")
def masked_log(d):
    js = """
const mask = s => s.slice(0, 4) + '*'.repeat(s.length - 8) + s.slice(-4);
for (const k of ['GITHUB_TOKEN', 'DB_PASSWORD', 'SERVICE_API_KEY'])
  console.log(new Date(0).toISOString(), 'config', k, '=', mask(process.env[k]), 'length', process.env[k].length);
"""
    return run(["node", "-e", js], d, extra=dict(S))


@case("clean", 7, "txt", None, "openssl text dump and PEM of a freshly made self-signed certificate.")
def certificate_text(d):
    run(["openssl", "req", "-x509", "-newkey", "rsa:3072", "-nodes", "-keyout", "key.pem", "-out", "cert.pem",
         "-days", "90", "-subj", "/CN=api.example.test/O=Acme", "-addext",
         "subjectAltName=DNS:api.example.test,DNS:db01.example.test"], d)
    return run(["openssl", "x509", "-in", "cert.pem", "-text"], d)


@case("clean", 8, "pem", None, "Freshly generated RSA private key from openssl.")
def private_key(d):
    return run(["openssl", "genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:4096"], d)


@case("clean", 9, "bin", None, "Three megabytes of random bytes from openssl.")
def random_blob(d):
    return run(["openssl", "rand", str(3 * 1024 * 1024)], d)


@case("clean", 10, "txt", None, "od -b dump of random bytes.")
def od_random(d):
    put(d, "seed.bin", random.Random(SEED + 1).randbytes(4096))
    return run(["od", "-b", "seed.bin"], d)


@case("clean", 11, "csv", None, "Large CSV of made-up sensor readings from Python csv.")
def readings_csv(d):
    code = """
import csv, random, sys
r = random.Random(42)
w = csv.writer(sys.stdout)
w.writerow(['seq', 'sensor', 'value', 'raw'])
for i in range(20000):
    w.writerow([i, 'ghp_%02d' % r.randrange(40), round(r.gauss(20, 4), 5), r.getrandbits(48)])
"""
    return run(["python3", "-c", code], d)


@case("clean", 12, "ini", None, "configparser file holding a different password of the same shape.")
def ini_other_password(d):
    code = """
import configparser, os, sys
c = configparser.ConfigParser()
c['database'] = {'host': 'db01.internal', 'user': 'app', 'password': os.environ['PW'].replace('%', '%%')}
c.write(sys.stdout)
"""
    return run(["python3", "-c", code], d, extra={"PW": OTHER_DB})


@case("clean", 13, "log", None, "curl -v log against a local server sending a different API key of the same shape.")
def curl_other_key(d):
    js = """
const http = require('http');
const s = http.createServer((q, r) => r.end('ok\\n'));
s.listen(0, '127.0.0.1', () => console.log(s.address().port));
"""
    with Server(d, js) as port:
        return run(["curl", "-sv", "--noproxy", "*", "-H", "X-Api-Key: " + OTHER_API,
                    "http://127.0.0.1:%d/v1/status" % port], d, merge=True)


@case("clean", 14, "b64", None, "coreutils base64 of a note with only the first 16 of 24 password characters and the last 24 of the token.")
def partial_base64(d):
    put(d, "note.txt", "old ticket: password began %s (rest lost)\ntoken ended %s\n" % (DB[:16], GH[-24:]))
    return run(["base64", "note.txt"], d)


@case("clean", 15, "patch", None, "git log -p of a repository that only ever held placeholder values in its example env file.")
def placeholder_history(d):
    run(["git", "init", "-q", "-b", "main"], d)
    put(d, ".env.example", "GITHUB_TOKEN=ghp_" + "x" * 36 + "\nDB_PASSWORD=change-me\nSERVICE_API_KEY=<43 chars base64url>\n")
    run(["git", "add", ".env.example"], d)
    run(["git", "commit", "-qm", "add example env"], d)
    put(d, ".env.example", "GITHUB_TOKEN=${GITHUB_TOKEN}\nDB_PASSWORD=${DB_PASSWORD}\nSERVICE_API_KEY=${SERVICE_API_KEY}\n")
    run(["git", "commit", "-qam", "use substitution"], d)
    return run(["git", "log", "-p"], d)
