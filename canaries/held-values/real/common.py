"""Shared helpers. Every child process gets a clean, made-up environment."""
import inspect, os, random, shutil, string, subprocess, sys, textwrap

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
WORK = os.path.join(ROOT, "work")
SEED = 731905

SIGNS = "!/+@$&%=~"
B64URL = string.ascii_letters + string.digits + "-_"


def _secrets():
    r = random.Random(SEED)
    an = string.ascii_letters + string.digits
    gh = "ghp_" + "".join(r.choice(an) for _ in range(36))
    while True:
        pw = ([r.choice(SIGNS) for _ in range(7)] + [r.choice(string.digits) for _ in range(6)]
              + [r.choice(string.ascii_letters) for _ in range(11)])
        r.shuffle(pw)
        pw = "".join(pw)
        if "%" in pw and "$" in pw and ("&" in pw or "!" in pw) and pw[0].isalpha():
            break
    while True:
        key = "".join(r.choice(B64URL) for _ in range(43))
        if "-" in key[1:-1] and "_" in key[1:-1] and key[0].isalnum():
            break
    return {"GITHUB_TOKEN": gh, "DB_PASSWORD": pw, "SERVICE_API_KEY": key}


S = _secrets()
GH, DB, API = S["GITHUB_TOKEN"], S["DB_PASSWORD"], S["SERVICE_API_KEY"]

CASES = []


def env(extra=None):
    e = {"PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": WORK, "LANG": "C.UTF-8",
         "TZ": "UTC", "GIT_CONFIG_NOSYSTEM": "1",
         "GIT_AUTHOR_NAME": "Dev", "GIT_AUTHOR_EMAIL": "dev@example.test",
         "GIT_COMMITTER_NAME": "Dev", "GIT_COMMITTER_EMAIL": "dev@example.test",
         "GIT_AUTHOR_DATE": "2026-11-03T10:15:00Z", "GIT_COMMITTER_DATE": "2026-11-03T10:15:00Z"}
    e.update(extra or {})
    return e


def run(argv, cwd, extra=None, inp=None, merge=False, check=True):
    p = subprocess.run(argv, cwd=cwd, env=env(extra), input=inp, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT if merge else subprocess.PIPE, timeout=60)
    if check and p.returncode:
        raise RuntimeError("%r failed %d: %r" % (argv[:3], p.returncode, (p.stderr or b"")[-500:]))
    return p.stdout


def put(cwd, name, data):
    path = os.path.join(cwd, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data.encode() if isinstance(data, str) else data)
    return path


def get(cwd, name):
    with open(os.path.join(cwd, name), "rb") as f:
        return f.read()


class Server:
    """Start a node script that listens on 127.0.0.1:0 and prints its port."""

    def __init__(self, cwd, js):
        self.cwd, self.js = cwd, js

    def __enter__(self):
        put(self.cwd, "server.js", self.js)
        self.p = subprocess.Popen(["node", "server.js"], cwd=self.cwd, env=env(), stdout=subprocess.PIPE)
        return int(self.p.stdout.readline())

    def __exit__(self, *a):
        self.p.kill()
        self.p.wait()


def _source(fn):
    """The case function plus the script constants it uses (helpers are in common.py)."""
    consts = "".join("%s = %r\n" % (n, fn.__globals__[n]) for n in fn.__code__.co_names
                     if n.isupper() and isinstance(fn.__globals__.get(n), str) and len(fn.__globals__[n]) > 60)
    return consts + textwrap.dedent(inspect.getsource(fn))


def case(kind, num, ext, secret, how):
    def deco(fn):
        name = "%s/%02d-%s.%s" % (kind, num, fn.__name__.replace("_", "-"), ext)
        CASES.append({"file": name, "secret": secret, "how": how, "fn": fn,
                      "command": _source(fn)})
        return fn
    return deco


def build(c):
    cwd = os.path.join(WORK, c["file"].replace("/", "_"))
    shutil.rmtree(cwd, ignore_errors=True)
    os.makedirs(cwd)
    data = c["fn"](cwd)
    put(OUT, c["file"], data)
