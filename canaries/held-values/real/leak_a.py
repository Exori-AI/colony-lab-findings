"""Leak cases holding GITHUB_TOKEN."""
import os, select, subprocess, sys
from common import *

G = "GITHUB_TOKEN"


@case("leak", 1, "diff", G, "git diff of a commit-pending change that removes a hard-coded token.")
def git_diff(d):
    run(["git", "init", "-q", "-b", "main"], d)
    put(d, "release.py", "import requests\n\nTOKEN = '%s'\nREPO = 'acme/widgets'\n" % GH)
    run(["git", "add", "release.py"], d)
    run(["git", "commit", "-qm", "add release script"], d)
    put(d, "release.py", "import os\nimport requests\n\nTOKEN = os.environ['GITHUB_TOKEN']\nREPO = 'acme/widgets'\n")
    return run(["git", "diff"], d)


@case("leak", 2, "bin", G, "Raw loose object from .git/objects for a committed env file.")
def git_loose_object(d):
    run(["git", "init", "-q", "-b", "main"], d)
    put(d, ".env", "# local only\nCI=false\nGITHUB_ORG=acme\nGITHUB_TOKEN=%s\nLOG_LEVEL=info\n" % GH)
    oid = run(["git", "hash-object", "-w", ".env"], d).decode().strip()
    return get(d, ".git/objects/%s/%s" % (oid[:2], oid[2:]))


@case("leak", 3, "txt", G, "od dump in 16-bit hex words of an env file.")
def od_words(d):
    put(d, "ci.env", "RUNNER=linux-x64\nGITHUB_TOKEN=%s\nRETRIES=3\n" % GH)
    return run(["od", "-A", "x", "-t", "x2", "ci.env"], d)


JSON_SERVER = """
const http = require('http');
const s = http.createServer((q, r) => { q.resume(); q.on('end', () => {
  r.setHeader('Content-Type', 'application/json'); r.end('{"ok":true}\\n'); }); });
s.listen(0, '127.0.0.1', () => console.log(s.address().port));
"""


@case("leak", 4, "log", G, "curl --trace-ascii log of a POST whose JSON body carries the token.")
def curl_trace_ascii(d):
    body = '{"name":"widgets-mirror","config":{"token":"%s","ssl":"1"},"events":["push"]}' % GH
    put(d, "hook.json", body)
    with Server(d, JSON_SERVER) as port:
        run(["curl", "-s", "--noproxy", "*", "--trace-ascii", "trace.log", "-o", "resp.json",
             "-H", "Content-Type: application/json", "--data-binary", "@hook.json",
             "http://127.0.0.1:%d/repos/acme/widgets/hooks" % port], d)
    return get(d, "trace.log")


SMTP_CLIENT = """
import os, smtplib, socket, socketserver, threading

class H(socketserver.StreamRequestHandler):
    def handle(self):
        self.wfile.write(b'220 mail.example.test ESMTP\\r\\n')
        for line in self.rfile:
            w = line.split()[0].upper()
            if w == b'EHLO':
                self.wfile.write(b'250-mail.example.test\\r\\n250 AUTH PLAIN\\r\\n')
            elif w == b'AUTH':
                self.wfile.write(b'235 2.7.0 Accepted\\r\\n')
            elif w == b'QUIT':
                self.wfile.write(b'221 bye\\r\\n'); return

srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
c = smtplib.SMTP('127.0.0.1', srv.server_address[1], local_hostname='build01')
c.set_debuglevel(1)
c.login('release-bot', os.environ['GITHUB_TOKEN'])
c.quit()
srv.shutdown()
"""


@case("leak", 5, "log", G, "Python smtplib debug output of a login that uses the token as password.")
def smtplib_debug(d):
    put(d, "notify.py", SMTP_CLIENT)
    return run(["python3", "notify.py"], d, extra={"GITHUB_TOKEN": GH}, merge=True)


@case("leak", 6, "uue", G, "Python uu module encoding of a netrc file.")
def uuencoded_netrc(d):
    put(d, "netrc", "machine github.com\n  login release-bot\n  password %s\n\nmachine pypi.example.test\n  login ci\n" % GH)
    run(["python3", "-W", "ignore", "-c", "import uu; uu.encode('netrc', 'netrc.uue')"], d)
    return get(d, "netrc.uue")


@case("leak", 7, "typescript", G, "script(1) recording of an interactive bash where a typo in the token was fixed with backspace.")
def script_session(d):
    p = subprocess.Popen(["script", "-q", "-f", "-c", "bash --norc --noprofile -i", "session.log"],
                         cwd=d, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         env=env({"TERM": "xterm", "PS1": "$ ", "HISTFILE": "/dev/null", "SHELL": "/bin/bash"}))
    fd = p.stdout.fileno()

    def drain(wait):
        got = b""
        while select.select([fd], [], [], wait)[0]:
            b = os.read(fd, 4096)
            if not b:
                break
            got += b
            wait = 0.05
        return got

    def typ(text):
        for ch in text:
            p.stdin.write(ch.encode())
            p.stdin.flush()
            drain(1.0)

    drain(3.0)
    typ("echo deploy shell\r")
    drain(0.3)
    typ("export GITHUB_TOKEN=" + GH[:17] + "qq" + "\x7f\x7f" + GH[17:] + "\r")
    typ("exit\r")
    drain(1.0)
    p.stdin.close()
    p.wait(timeout=20)
    return get(d, "session.log")


@case("leak", 8, "db", G, "SQLite database file made by Python sqlite3 with the token in a settings table.")
def sqlite_settings(d):
    code = """
import os, sqlite3
c = sqlite3.connect('app.db')
c.execute('create table settings(key text primary key, value text)')
c.executemany('insert into settings values(?,?)', [('theme', 'dark'),
    ('github.token', os.environ['GITHUB_TOKEN']), ('sync.interval', '300')])
c.commit(); c.close()
"""
    run(["python3", "-c", code], d, extra={"GITHUB_TOKEN": GH})
    return get(d, "app.db")


BR_SERVER = """
const http = require('http'), zlib = require('zlib');
const body = JSON.stringify({ installation: { id: 4411, account: 'acme' },
  permissions: { contents: 'write', metadata: 'read' }, token: '%s',
  repositories: ['acme/widgets', 'acme/gadgets', 'acme/widgets-docs'] }, null, 2);
const s = http.createServer((q, r) => {
  r.writeHead(200, { 'Content-Type': 'application/json', 'Content-Encoding': 'br' });
  r.end(zlib.brotliCompressSync(body));
});
s.listen(0, '127.0.0.1', () => console.log(s.address().port));
"""


@case("leak", 9, "br", G, "Brotli-compressed HTTP response body saved by curl without --compressed.")
def brotli_response(d):
    with Server(d, BR_SERVER % GH) as port:
        run(["curl", "-s", "--noproxy", "*", "-H", "Accept-Encoding: br", "-o", "resp.br",
             "http://127.0.0.1:%d/app/installations/4411/access_tokens" % port], d)
    return get(d, "resp.br")


@case("leak", 10, "jsonl", G, "Node log lines where a Buffer holding the token went through JSON.stringify.")
def node_json_buffer(d):
    js = """
const creds = { user: 'release-bot', secret: Buffer.from(process.env.GITHUB_TOKEN) };
console.log(JSON.stringify({ level: 'info', msg: 'starting publisher', pid: process.pid }));
console.log(JSON.stringify({ level: 'debug', msg: 'loaded credentials', creds }));
console.log(JSON.stringify({ level: 'info', msg: 'ready' }));
"""
    return run(["node", "-e", js], d, extra={"GITHUB_TOKEN": GH})
