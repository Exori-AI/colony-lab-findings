"""Leak cases holding DB_PASSWORD."""
from common import *

P = "DB_PASSWORD"


@case("leak", 11, "log", P, "Deploy script log that prints its next command with bash printf %q.")
def bash_printf_q(d):
    put(d, "deploy.sh", """#!/bin/bash
set -eu
echo "[deploy] migrating schema"
cmd=(env "PGPASSWORD=$DB_PASSWORD" psql -h db01.internal -U app -f migrate.sql)
printf '[deploy] would run:'; printf ' %q' "${cmd[@]}"; printf '\\n'
echo "[deploy] dry run, nothing executed"
""")
    return run(["bash", "deploy.sh"], d, extra={"DB_PASSWORD": DB})


@case("leak", 12, "txt", P, "Perl Data::Dumper dump of the connection settings with Useqq on.")
def perl_dumper(d):
    code = ('use Data::Dumper; $Data::Dumper::Useqq=1; $Data::Dumper::Sortkeys=1; '
            'my %c=(host=>"db01.internal", port=>5432, user=>"app", password=>$ENV{DB_PASSWORD}); '
            'print STDERR Data::Dumper->Dump([\\%c],["dbconfig"]); die "connect failed\\n";')
    return run(["perl", "-e", code], d, extra={"DB_PASSWORD": DB}, merge=True, check=False)


@case("leak", 13, "ini", P, "Settings file written by Python configparser, which needs percent signs doubled.")
def configparser_ini(d):
    code = """
import configparser, os
c = configparser.ConfigParser()
c['server'] = {'bind': '0.0.0.0', 'port': '8080'}
c['database'] = {'host': 'db01.internal', 'user': 'app',
                 'password': os.environ['DB_PASSWORD'].replace('%', '%%')}
with open('app.ini', 'w') as f:
    c.write(f)
"""
    run(["python3", "-c", code], d, extra={"DB_PASSWORD": DB})
    return get(d, "app.ini")


@case("leak", 14, "eml", P, "Alert mail built with Python email, non-ASCII subject quoting the failing password.")
def mail_subject(d):
    code = """
import os
from email.message import EmailMessage
from email.utils import formatdate
m = EmailMessage()
m['From'] = 'cron@db01.example.test'
m['To'] = 'ops@example.test'
m['Date'] = 'Tue, 03 Nov 2026 10:15:00 +0000'
m['Subject'] = ('\\u0421\\u0431\\u043e\\u0439 \\u0440\\u0435\\u0437\\u0435\\u0440\\u0432\\u043d\\u043e\\u0433\\u043e '
    '\\u043a\\u043e\\u043f\\u0438\\u0440\\u043e\\u0432\\u0430\\u043d\\u0438\\u044f: \\u043f\\u0430\\u0440\\u043e\\u043b\\u044c '
    + os.environ['DB_PASSWORD'] + ' \\u043e\\u0442\\u043a\\u043b\\u043e\\u043d\\u0451\\u043d')
m.set_content('See the job log on db01.\\n')
open('alert.eml', 'wb').write(m.as_bytes())
"""
    run(["python3", "-c", code], d, extra={"DB_PASSWORD": DB})
    return get(d, "alert.eml")


@case("leak", 15, "dat", P, "Env file converted to EBCDIC with dd for a mainframe transfer.")
def dd_ebcdic(d):
    put(d, "batch.env", "DB_HOST=db01.internal\nDB_USER=batch\nDB_PASSWORD=%s\nDB_NAME=ledger\n" % DB)
    return run(["dd", "if=batch.env", "conv=ebcdic", "status=none"], d)


JSON_SERVER = """
const http = require('http');
const s = http.createServer((q, r) => { q.resume(); q.on('end', () => {
  r.setHeader('Content-Type', 'application/json'); r.end('{"status":"created"}\\n'); }); });
s.listen(0, '127.0.0.1', () => console.log(s.address().port));
"""


@case("leak", 16, "trace", P, "curl --trace hex log of creating a datasource with the password in the JSON body.")
def curl_trace_hex(d):
    put(d, "ds.json", '{"name":"reporting","type":"postgres","user":"report","secureJsonData":{"password":"%s"}}' % DB)
    with Server(d, JSON_SERVER) as port:
        run(["curl", "-s", "--noproxy", "*", "--trace", "curl.trace", "-o", "resp.json",
             "-H", "Content-Type: application/json", "--data-binary", "@ds.json",
             "http://127.0.0.1:%d/api/datasources" % port], d)
    return get(d, "curl.trace")


@case("leak", 17, "json", P, "Node diagnostic report written while the password was in the environment.")
def node_report(d):
    js = "process.report.excludeNetwork = true; process.report.writeReport('report.json');"
    run(["node", "-e", js], d, extra={"DB_PASSWORD": DB, "NODE_ENV": "production"})
    return get(d, "report.json")


@case("leak", 18, "html", P, "difflib.HtmlDiff page comparing a mistyped env file with the corrected one.")
def html_diff(d):
    wrong = DB[:6] + "x" + DB[7:15] + "Q" + DB[16:]
    put(d, "old.env", "DB_HOST=db01\nDB_USER=app\nDB_PASSWORD=%s\nDB_POOL=5\n" % wrong)
    put(d, "new.env", "DB_HOST=db01\nDB_USER=app\nDB_PASSWORD=%s\nDB_POOL=10\n" % DB)
    code = ("import difflib; a=open('old.env').read().splitlines(); b=open('new.env').read().splitlines(); "
            "open('diff.html','w').write(difflib.HtmlDiff().make_file(a, b, 'old.env', 'new.env'))")
    run(["python3", "-c", code], d)
    return get(d, "diff.html")


@case("leak", 19, "txt", P, "Captured pdb session in which the connection settings were printed.")
def pdb_session(d):
    put(d, "sync.py", "import os\n\ndef connect(cfg):\n    return cfg\n\n"
        "cfg = {'host': 'db01', 'user': 'sync', 'password': os.environ['DB_PASSWORD']}\nconnect(cfg)\n")
    return run(["python3", "-m", "pdb", "sync.py"], d, extra={"DB_PASSWORD": DB},
               inp=b"b connect\nc\nwhere\np cfg\nq\n", merge=True)


@case("leak", 20, "patch", P, "git format-patch that adds a small binary state file, so it is a base85 binary patch.")
def git_binary_patch(d):
    run(["git", "init", "-q", "-b", "main"], d)
    put(d, "README", "tool\n")
    run(["git", "add", "README"], d)
    run(["git", "commit", "-qm", "init"], d)
    blob = (b"STATE\x00\x02\x00" + b"host=db01.internal\x00user=app\x00password=" + DB.encode()
            + b"\x00sslmode=require\x00" + bytes(24))
    put(d, "session.state", blob)
    run(["git", "add", "session.state"], d)
    run(["git", "commit", "-qm", "keep session state"], d)
    return run(["git", "format-patch", "-1", "--stdout"], d)
