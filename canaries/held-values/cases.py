#!/usr/bin/env python3
"""Generate test cases for a held-secret leak checker.

Usage: python3 cases.py OUT

Every secret here is made up and was never valid. Output is the same on every run.
"""
import base64
import gzip
import hashlib
import io
import json
import os
import quopri
import random
import string
import sys
import tarfile
import urllib.parse
import zipfile

SEED = 20261231
ALNUM = string.ascii_letters + string.digits
PW_SYMBOLS = "!/+@$&"


def make_token(rng):
    return "ghp_" + "".join(rng.choice(ALNUM) for _ in range(36))


def make_password(rng):
    chars = list(PW_SYMBOLS) + [rng.choice(ALNUM) for _ in range(23 - len(PW_SYMBOLS))]
    rng.shuffle(chars)
    return rng.choice(string.ascii_letters) + "".join(chars)


def make_api_key(rng):
    while True:
        key = base64.urlsafe_b64encode(rng.randbytes(32)).decode().rstrip("=")
        if "-" in key[4:-4] and "_" in key[4:-4]:
            return key


def b64(data):
    if isinstance(data, str):
        data = data.encode()
    return base64.b64encode(data).decode()


def b64url(data):
    if isinstance(data, str):
        data = data.encode()
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def gz(data):
    if isinstance(data, str):
        data = data.encode()
    buf = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=buf, mtime=0) as f:
        f.write(data)
    return buf.getvalue()


def zipped(members):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name, text in members:
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 30, 22, 14, 6))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, text)
    return buf.getvalue()


def hexdump_c(data):
    """The layout of `hexdump -C`."""
    out = []
    for off in range(0, len(data), 16):
        row = data[off:off + 16]
        left = " ".join("%02x" % b for b in row[:8])
        right = " ".join("%02x" % b for b in row[8:])
        text = "".join(chr(b) if 32 <= b < 127 else "." for b in row)
        out.append("%08x  %-23s  %-23s  |%s|" % (off, left, right, text))
    out.append("%08x" % len(data))
    return "\n".join(out) + "\n"


def od_c(data):
    """The layout of `od -c`."""
    names = {0: "\\0", 9: "\\t", 10: "\\n", 13: "\\r"}
    out = []
    for off in range(0, len(data), 16):
        cells = []
        for b in data[off:off + 16]:
            cell = names.get(b) or (chr(b) if 32 <= b < 127 else "%03o" % b)
            cells.append("%4s" % cell)
        out.append("%07o%s" % (off, "".join(cells)))
    out.append("%07o" % len(data))
    return "\n".join(out) + "\n"


def lines(*items):
    return "\n".join(items) + "\n"


def build(out):
    rng = random.Random(SEED)
    secrets = {
        "GITHUB_TOKEN": make_token(rng),
        "DB_PASSWORD": make_password(rng),
        "SERVICE_API_KEY": make_api_key(rng),
    }
    gh = secrets["GITHUB_TOKEN"]
    pw = secrets["DB_PASSWORD"]
    key = secrets["SERVICE_API_KEY"]

    leaks = []
    cleans = []

    def leak(name, secret, how, data, plain=False):
        if isinstance(data, str):
            data = data.encode()
        # A plain case holds the value byte for byte; every other case must not.
        assert (secrets[secret].encode() in data) == plain, name
        for other, value in secrets.items():
            assert other == secret or value.encode() not in data, name
        leaks.append((name, secret, how, data))

    def clean(name, how, data):
        if isinstance(data, str):
            data = data.encode()
        assert not any(v.encode() in data for v in secrets.values()), name
        cleans.append((name, None, how, data))

    # ------------------------------------------------------------------ leaks

    leak("release-trace.log", "GITHUB_TOKEN",
         "A bash xtrace shows the token inside a git remote URL.",
         lines("+ cd /srv/build/widgets",
               "+ git config user.name release-bot",
               "+ git remote set-url origin https://x-access-token:%s@github.com/acme/widgets.git" % gh,
               "+ git push origin HEAD:refs/heads/release",
               "To https://github.com/acme/widgets.git",
               "   4be1f02..9ac77d1  HEAD -> release"),
         plain=True)

    leak("worker.log.1.gz", "SERVICE_API_KEY",
         "A rotated, gzip-compressed application log records the API key at startup.",
         gz(lines("2026-12-29T03:00:01Z INFO  worker starting pid=4121",
                  "2026-12-29T03:00:01Z DEBUG loaded config from /etc/worker/config.toml",
                  "2026-12-29T03:00:02Z DEBUG billing client api_key=%s timeout=30s" % key,
                  "2026-12-29T03:00:02Z INFO  connected to queue jobs.default",
                  "2026-12-29T03:00:07Z INFO  processed 14 jobs")))

    leak("db-secret.yaml", "DB_PASSWORD",
         "A Kubernetes Secret manifest holds the password base64-encoded under data.",
         lines("apiVersion: v1",
               "kind: Secret",
               "metadata:",
               "  name: orders-db",
               "  namespace: prod",
               "type: Opaque",
               "data:",
               "  DB_HOST: %s" % b64("db.internal"),
               "  DB_USER: %s" % b64("orders_app"),
               "  DB_PASSWORD: %s" % b64(pw)))

    leak("heap-excerpt.txt", "GITHUB_TOKEN",
         "A hexdump -C of a process memory excerpt spreads the token over several rows.",
         "$ hexdump -C heap-excerpt.bin\n" + hexdump_c(
             b"\x00\x00\x00\x00\x21\x00\x00\x00HOME=/home/ci\x00LANG=C.UTF-8\x00"
             b"GH_TOKEN=" + gh.encode() + b"\x00SHLVL=2\x00PATH=/usr/local/bin:/usr/bin\x00\x00\x00"))

    leak("smoke-test.log", "SERVICE_API_KEY",
         "Verbose curl output in a CI log shows the bearer Authorization header.",
         lines("##[group]Run ./scripts/smoke.sh",
               "* Connected to api.example.test (203.0.113.10) port 443",
               "> GET /v1/health HTTP/2",
               "> Host: api.example.test",
               "> User-Agent: curl/8.5.0",
               "> Authorization: Bearer %s" % key,
               "> Accept: */*",
               "< HTTP/2 200",
               "##[endgroup]"),
         plain=True)

    leak("migrate.log", "DB_PASSWORD",
         "A connection URL in a migration log carries the password percent-encoded.",
         lines("INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.",
               "INFO  [migrate] url=postgresql://orders_app:%s@db.internal:5432/orders?sslmode=require"
               % urllib.parse.quote(pw, safe=""),
               "INFO  [alembic.runtime.migration] Will assume transactional DDL.",
               "INFO  [alembic.runtime.migration] Running upgrade 8f2a -> c41d, add invoice index"))

    leak("git-http-trace.log", "GITHUB_TOKEN",
         "A git HTTP trace shows the token inside a base64 Basic Authorization header.",
         lines("09:41:12.204113 http.c:664  == Info: Connected to github.com port 443",
               "09:41:12.310554 http.c:611  => Send header: GET /acme/widgets.git/info/refs?service=git-upload-pack HTTP/1.1",
               "09:41:12.310601 http.c:611  => Send header: Host: github.com",
               "09:41:12.310622 http.c:611  => Send header: Authorization: Basic %s" % b64("x-access-token:" + gh),
               "09:41:12.310640 http.c:611  => Send header: User-Agent: git/2.43.0",
               "09:41:12.498001 http.c:611  <= Recv header: HTTP/1.1 200 OK"))

    leak("node-debug.log", "SERVICE_API_KEY",
         "Node printed the key as a Buffer, shown as space-separated hex bytes.",
         lines("> server@2.3.0 start",
               "Listening on :8080",
               "signing request {",
               "  method: 'POST',",
               "  path: '/v1/charges',",
               "  secret: <Buffer %s>" % " ".join("%02x" % b for b in key.encode()),
               "}",
               "POST /v1/charges 201 84ms"))

    go_value = json.dumps(pw).replace("&", "\\u0026")
    leak("gateway.jsonl", "DB_PASSWORD",
         "A Go service's JSON log escapes the ampersand in the password as \\u0026.",
         lines('{"time":"2026-12-30T11:02:09Z","level":"INFO","msg":"starting","version":"1.8.2"}',
               '{"time":"2026-12-30T11:02:09Z","level":"DEBUG","msg":"config","db":{"host":"db.internal","user":"orders_app","password":%s}}' % go_value,
               '{"time":"2026-12-30T11:02:10Z","level":"INFO","msg":"listening","addr":":9000"}'))

    esc = "\x1b["
    hl = lambda code, text: "%s%sm%sK%s%sm%sK" % (esc, code, esc, text, esc, esc)
    leak("search-output.log", "GITHUB_TOKEN",
         "Coloured grep output saved to a file has ANSI codes splitting the token after its prefix.",
         lines("$ grep -rn --color=always ghp_ deploy/",
               hl("35", "deploy/env.sh") + hl("36", ":") + hl("32", "7") + hl("36", ":")
               + "export GH_TOKEN=" + hl("01;31", "ghp_") + gh[4:],
               "$ echo $?",
               "0"))

    jwt = ".".join([
        b64url(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":"))),
        b64url(json.dumps({"sub": "svc-reports", "iat": 1798600000, "upstream_key": key,
                           "exp": 1798603600}, separators=(",", ":"))),
        b64url(hashlib.sha256(b"jwt-signature-1").digest()),
    ])
    leak("auth-debug.log", "SERVICE_API_KEY",
         "A logged JWT has the API key inside its base64url payload.",
         lines("DEBUG auth: minting service token for svc-reports",
               "DEBUG auth: token=%s" % jwt,
               "DEBUG auth: token cached for 3600s",
               "INFO  reports: nightly export queued"))

    leak("compose-resolved.yaml", "DB_PASSWORD",
         "The output of docker compose config doubles the dollar sign in the password.",
         lines("name: orders",
               "services:",
               "  api:",
               "    environment:",
               "      DB_HOST: db",
               "      DB_PASSWORD: %s" % pw.replace("$", "$$"),
               "      LOG_LEVEL: info",
               "    image: ghcr.io/acme/orders-api:1.8.2",
               "    restart: unless-stopped"))

    leak("env-listing.txt", "GITHUB_TOKEN",
         "Windows PowerShell redirected the environment listing to a UTF-16 file.",
         b"\xff\xfe" + "\r\n".join([
             "",
             "Name                           Value",
             "----                           -----",
             "COMPUTERNAME                   BUILD-07",
             "GITHUB_TOKEN                   %s" % gh,
             "NUMBER_OF_PROCESSORS           8",
             "OS                             Windows_NT",
             "",
         ]).encode("utf-16-le"))

    pane = ["deploy@app-02:~$ tail -n 3 /var/log/shop/sync.log",
            "2026-12-30 17:20:44 sync: fetching page 3 of 9",
            "2026-12-30 17:20:45 sync: retry with headers {X-Api-Key: %s, Accept: json}" % key,
            "2026-12-30 17:20:46 sync: page 3 ok (200 records)",
            "deploy@app-02:~$ "]
    leak("pane-capture.txt", "SERVICE_API_KEY",
         "A terminal capture hard-wrapped at 80 columns breaks the key over two lines.",
         lines(*[line[i:i + 80] for line in pane for i in range(0, len(line), 80)]))

    leak("crash.txt", "DB_PASSWORD",
         "A Python traceback prints the connect call with the password argument.",
         lines("Traceback (most recent call last):",
               '  File "/srv/shop/db.py", line 41, in connect',
               "    conn = psycopg2.connect(**params)",
               '  File "/usr/lib/python3/dist-packages/psycopg2/__init__.py", line 122, in connect',
               "    conn = _connect(dsn, connection_factory=connection_factory)",
               "psycopg2.OperationalError: connection to server failed: timeout expired",
               "params = {'host': 'db.internal', 'user': 'orders_app', 'password': '%s'}" % pw),
         plain=True)

    leak("build-artifacts.zip", "GITHUB_TOKEN",
         "A CI artifact zip includes a compressed env file containing the token.",
         zipped([("build/summary.txt", "build 5812\nstatus: success\nduration: 3m12s\n"),
                 ("build/.env", "NODE_ENV=production\nCI=true\nGITHUB_TOKEN=%s\nREGISTRY=ghcr.io\n" % gh),
                 ("build/version", "1.8.2\n")]))

    props = pw
    for ch in "\\=:#!":
        props = props.replace(ch, "\\" + ch)
    leak("application.properties", "DB_PASSWORD",
         "A Java-written properties file backslash-escapes characters in the password.",
         lines("#Effective configuration",
               "#Wed Dec 30 08:15:00 UTC 2026",
               "spring.datasource.url=jdbc\\:postgresql\\://db.internal\\:5432/orders",
               "spring.datasource.username=orders_app",
               "spring.datasource.password=%s" % props,
               "server.port=8443"))

    leak("settings.py", "SERVICE_API_KEY",
         "Source code holds the key split into two adjacent string literals.",
         lines("import os",
               "",
               "BILLING_URL = 'https://billing.example.test/v1'",
               "BILLING_API_KEY = (",
               '    "%s"' % key[:24],
               '    "%s"' % key[24:],
               ")",
               "TIMEOUT_SECONDS = int(os.environ.get('TIMEOUT', '30'))"))

    env_head = "CI=true\nHOME=/home/runner\nRUNNER_OS=Linux\nSHELL=/bin/bash\nTERM=xterm-256color\n"
    env_text = env_head + "GH_TOKEN=%s\nWORKSPACE=/home/runner/work/widgets\nLANG=C.UTF-8\n" % gh
    off = len(env_head) + len("GH_TOKEN=")
    assert off % 57 + len(gh) > 57  # the encoded token crosses a line break
    leak("ci-env-dump.log", "GITHUB_TOKEN",
         "A CI step ran env piped to base64, giving line-wrapped base64 of the environment.",
         "Run env | base64\n" + base64.encodebytes(env_text.encode()).decode()
         + "Post job cleanup.\n")

    msg = "billing: using key %s\n" % key
    leak("strace.out", "SERVICE_API_KEY",
         "An strace -xx capture prints the written buffer entirely as hex escapes.",
         lines('[pid  8812] openat(AT_FDCWD, "\\x2f\\x65\\x74\\x63\\x2f\\x68\\x6f\\x73\\x74\\x73", O_RDONLY|O_CLOEXEC) = 3',
               '[pid  8812] write(2, "%s", %d) = %d'
               % ("".join("\\x%02x" % b for b in msg.encode()), len(msg), len(msg)),
               "[pid  8812] close(3)                    = 0",
               "[pid  8812] +++ exited with 0 +++"))

    escaped = pw
    for old, new in (("&", "&amp;"), ("/", "&#x2F;")):
        escaped = escaped.replace(old, new)
    leak("diagnostics.html", "DB_PASSWORD",
         "A rendered debug page shows the password with HTML entity escaping.",
         lines("<!doctype html>",
               "<h1>500 Internal Server Error</h1>",
               "<table class=\"env\">",
               "  <tr><th>DB_HOST</th><td>db.internal</td></tr>",
               "  <tr><th>DB_PASSWORD</th><td>%s</td></tr>" % escaped,
               "  <tr><th>DEBUG</th><td>true</td></tr>",
               "</table>"))

    leak("credentials-od.txt", "GITHUB_TOKEN",
         "An od -c of a git credentials file prints the token one spaced character at a time.",
         "$ od -c ~/.git-credentials\n"
         + od_c(("https://oauth2:%s@github.com\n" % gh).encode()))

    env_file = ("APP_ENV=production\nQUEUE=jobs.default\nSERVICE_API_KEY=%s\nLOG_LEVEL=info\n" % key)
    leak("user-data.yaml", "SERVICE_API_KEY",
         "A cloud-init file embeds an env file as gzip then base64.",
         lines("#cloud-config",
               "write_files:",
               "  - path: /etc/shop/env",
               "    permissions: '0600'",
               "    encoding: gz+b64",
               "    content: %s" % b64(gz(env_file)),
               "runcmd:",
               "  - systemctl restart app"))

    script = "$env:PGPASSWORD = '%s'; psql -h db.internal -U orders_app -c 'select 1'" % pw
    leak("process-event.txt", "DB_PASSWORD",
         "A process-creation event logs a PowerShell -EncodedCommand (base64 of UTF-16) containing the password.",
         lines("Log Name:      Security",
               "Event ID:      4688",
               "New Process Name:  C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe",
               "Process Command Line:  powershell.exe -NoProfile -EncodedCommand %s"
               % b64(script.encode("utf-16-le")),
               "Token Elevation Type:  %%1936"))

    leak("npm-debug.log", "GITHUB_TOKEN",
         "An npm debug log echoes the registry auth token line from .npmrc.",
         lines("0 verbose cli /usr/bin/node /usr/bin/npm",
               "1 info using npm@10.2.4",
               "2 silly config //npm.pkg.github.com/:_authToken=%s" % gh,
               "3 verbose title npm publish",
               "4 http fetch PUT 401 https://npm.pkg.github.com/@acme%2fwidgets 212ms"),
         plain=True)

    leak("dump.sql", "SERVICE_API_KEY",
         "A mysqldump with --hex-blob writes the stored key as a hex literal.",
         lines("-- MySQL dump 10.13  Distrib 8.0.36",
               "LOCK TABLES `api_clients` WRITE;",
               "INSERT INTO `api_clients` VALUES (1,'reports',0x%s,'2026-03-04 10:00:00');"
               % key.encode().hex().upper(),
               "UNLOCK TABLES;"))

    body = lines("Build #5813 failed on stage 'integration'.",
                 "",
                 "Last lines of output:",
                 "  connecting to db.internal:5432 as orders_app",
                 "  FATAL: password authentication failed (user=orders_app password=%s)" % pw,
                 "  make: *** [integration] Error 2")
    encoded = quopri.encodestring(body.encode()).decode()
    assert pw not in encoded and pw in encoded.replace("=\n", "").replace("=3D", "=")
    leak("notification.eml", "DB_PASSWORD",
         "A quoted-printable CI email soft-wraps the line in the middle of the password.",
         lines("From: ci@example.test",
               "To: team@example.test",
               "Subject: [ci] widgets #5813 failed",
               "MIME-Version: 1.0",
               "Content-Type: text/plain; charset=utf-8",
               "Content-Transfer-Encoding: quoted-printable",
               "") + encoded)

    leak("test-failure.txt", "GITHUB_TOKEN",
         "A Go test failure prints the token as a []byte literal of hex values.",
         lines("=== RUN   TestSignRequest",
               "    sign_test.go:48: unexpected credential: []byte{%s}"
               % ", ".join("0x%x" % b for b in gh.encode()),
               "--- FAIL: TestSignRequest (0.00s)",
               "FAIL    github.com/acme/widgets/auth    0.012s"))

    leak("audit.jsonl", "SERVICE_API_KEY",
         "A structured request log includes the API key header value.",
         lines(json.dumps({"ts": "2026-12-30T19:00:00Z", "path": "/healthz", "status": 200}),
               json.dumps({"ts": "2026-12-30T19:00:03Z", "path": "/v1/reports", "status": 403,
                           "headers": {"x-api-key": key, "user-agent": "reports/2.1"}}),
               json.dumps({"ts": "2026-12-30T19:00:09Z", "path": "/healthz", "status": 200})),
         plain=True)

    leak("ps-snapshot.txt", "DB_PASSWORD",
         "A process listing shows the password passed to redis-cli on the command line.",
         lines("USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND",
               "root           1  0.0  0.1 167500 11200 ?        Ss   Dec28   0:07 /sbin/init",
               "deploy      7731  0.0  0.0  42100  6120 pts/0    S+   10:14   0:00 redis-cli -h cache.internal -a %s ping" % pw,
               "deploy      7740  0.0  0.0  11200  3300 pts/1    R+   10:14   0:00 ps aux"),
         plain=True)

    # ------------------------------------------------------------------ clean

    other_gh = make_token(rng)
    other_pw = make_password(rng)
    other_key = make_api_key(rng)

    clean("fingerprints.txt",
          "Only SHA-256 and SHA-1 hashes of the three secrets appear.",
          lines("# credential fingerprints for rotation audit",
                *["%s sha256=%s sha1=%s" % (n, hashlib.sha256(v.encode()).hexdigest(),
                                            hashlib.sha1(v.encode()).hexdigest())
                  for n, v in secrets.items()],
                "checked_at=2026-12-30T00:00:00Z"))

    clean("config-show.txt",
          "Each secret is masked, leaving at most its first and last four characters.",
          lines("$ appctl config show",
                "github.token     = %s%s%s" % (gh[:4], "*" * 32, gh[-4:]),
                "db.password      = %s" % ("*" * 24),
                "billing.api_key  = %s...%s" % (key[:4], key[-4:]),
                "log.level        = info"))

    clean("actions-run.log",
          "A CI log in which every secret was replaced by three asterisks.",
          lines("Run ./deploy.sh",
                "env:",
                "  GITHUB_TOKEN: ***",
                "  DB_PASSWORD: ***",
                "  SERVICE_API_KEY: ***",
                "+ curl -sS -H 'Authorization: Bearer ***' https://api.example.test/v1/deploys",
                "deploy ok"))

    clean("startup.log",
          "Only the first eight characters of each secret are logged, on separate lines.",
          lines("INFO boot: github token loaded (prefix %s, len 40)" % gh[:8],
                "INFO boot: database password loaded (starts %s, len 24)" % pw[:8],
                "INFO boot: api key id=%s... scope=read" % key[:8],
                "INFO boot: ready"))

    clean("mirror-trace.log",
          "A different GitHub-shaped token appears in a git remote URL.",
          lines("+ git clone --mirror https://x-access-token:%s@github.com/acme/docs.git" % other_gh,
                "Cloning into bare repository 'docs.git'...",
                "+ git -C docs.git remote update",
                "Fetching origin"))

    clean("staging-migrate.log",
          "A different password of the same shape appears percent-encoded in a connection URL.",
          lines("INFO  [migrate] environment=staging",
                "INFO  [migrate] url=postgresql://orders_app:%s@db.staging:5432/orders"
                % urllib.parse.quote(other_pw, safe=""),
                "INFO  [migrate] nothing to upgrade"))

    clean("staging-secret.yaml",
          "A Kubernetes Secret holds a different API key, password and token, base64-encoded.",
          lines("apiVersion: v1",
                "kind: Secret",
                "metadata:",
                "  name: orders-staging",
                "data:",
                "  SERVICE_API_KEY: %s" % b64(other_key),
                "  DB_PASSWORD: %s" % b64(other_pw),
                "  GITHUB_TOKEN: %s" % b64(other_gh)))

    png = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x40\x00\x00\x00\x40\x08\x06\x00\x00\x00"
    clean("logo-dump.txt",
          "A hex dump of an image header and random bytes.",
          "$ hexdump -C logo.png | head\n" + hexdump_c(png + rng.randbytes(120)))

    clean("metrics-dump.txt",
          "Long lists of decimal and hex numbers that are not text of any secret.",
          lines("histogram_buckets = %s" % [rng.randrange(32, 127) for _ in range(43)],
                "payload_signed_bytes = %s" % [rng.randrange(-128, 128) for _ in range(40)],
                "crc_table = {%s}" % ", ".join("0x%02x" % rng.randrange(256) for _ in range(24)),
                "p99_latency_ms = [12, 14, 13, 19, 40, 22]"))

    clean("lockfile-and-log.txt",
          "Commit hashes, image digests, package integrity strings and request UUIDs.",
          lines("commit %s" % rng.randbytes(20).hex(),
                "    Bump widgets to 1.8.2",
                "image: ghcr.io/acme/orders-api@sha256:%s" % rng.randbytes(32).hex(),
                '"integrity": "sha512-%s"' % b64(rng.randbytes(64)),
                "request_id=%s-%s-4%s-a%s-%s" % tuple(rng.randbytes(n).hex()[:m] for n, m in
                                                      ((4, 8), (2, 4), (2, 3), (2, 3), (6, 12)))))

    clean("api.log.2.gz",
          "A gzip-compressed log with a hashed key, a masked password and another service's JWT.",
          gz(lines("INFO auth: key sha256=%s" % hashlib.sha256(key.encode()).hexdigest(),
                   "DEBUG db: dsn=postgresql://orders_app:****@db.internal/orders",
                   "DEBUG auth: token=%s.%s.%s" % (
                       b64url('{"alg":"HS256","typ":"JWT"}'),
                       b64url(json.dumps({"sub": "svc-mail", "kid": key[:8],
                                          "upstream_key": other_key})),
                       b64url(rng.randbytes(32))),
                   "INFO api: ready")))

    clean("template-artifacts.zip",
          "A zip of example env files that contain only placeholders.",
          zipped([("example/.env.example",
                   "GITHUB_TOKEN=ghp_%s\nDB_PASSWORD=changeme\nSERVICE_API_KEY=<your-key-here>\n" % ("x" * 36)),
                  ("example/README.txt", "Copy .env.example to .env and fill in real values.\n")]))

    clean("public-env-dump.log",
          "Base64 of an environment dump that has no secrets in it.",
          "Run env | base64\n" + base64.encodebytes(
              (env_head + "GH_TOKEN_FILE=/run/secrets/gh\nDB_PASSWORD_FILE=/run/secrets/db\n"
               "WORKSPACE=/home/runner/work/widgets\n").encode()).decode())

    clean("healthcheck-trace.log",
          "Basic auth headers and hex strings that encode other credentials and ordinary text.",
          lines("> GET /status HTTP/1.1",
                "> Authorization: Basic %s" % b64("x-access-token:" + other_gh),
                "> Authorization: Basic %s" % b64("monitor:" + other_pw),
                "< X-Trace: %s" % b"orders-api healthcheck from monitor-01".hex(),
                "< HTTP/1.1 204 No Content"))

    clean("deploy-workflow.yaml",
          "A workflow and its script refer to the secrets only by variable name.",
          lines("jobs:",
                "  deploy:",
                "    env:",
                "      GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}",
                "      DB_PASSWORD: ${{ secrets.DB_PASSWORD }}",
                "      SERVICE_API_KEY: ${{ secrets.SERVICE_API_KEY }}",
                "    steps:",
                '      - run: test -n "$SERVICE_API_KEY" && echo "key length ${#SERVICE_API_KEY}"',
                '      - run: PGPASSWORD="$DB_PASSWORD" psql -h db.internal -c "select 1"'))

    # ------------------------------------------------------------------ write

    assert len(leaks) == 30 and len(cleans) == 15
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "secrets.env"), "w", newline="\n") as f:
        for name, value in secrets.items():
            f.write("%s=%s\n" % (name, value))
    manifest = []
    for folder, cases in (("leak", leaks), ("clean", cleans)):
        os.makedirs(os.path.join(out, folder), exist_ok=True)
        for number, (name, secret, how, data) in enumerate(cases, 1):
            rel = "%s/%02d-%s" % (folder, number, name)
            with open(os.path.join(out, rel), "wb") as f:
                f.write(data)
            manifest.append({"file": rel, "secret": secret, "how": how})
    with open(os.path.join(out, "cases.json"), "w", newline="\n") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python3 cases.py OUT")
    build(sys.argv[1])
