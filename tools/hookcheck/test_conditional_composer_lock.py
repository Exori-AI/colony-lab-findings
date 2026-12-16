#!/usr/bin/env python3
"""--build CONDITIONAL mark for Composer update events beside a lock (written 16 Dec before the code, after blind set 7
H13/H24). getcomposer.org/doc/articles/scripts.md: post-install-cmd "occurs after the install command has been executed
with a lock file present"; post-update-cmd occurs after update, or after install with no lock file. So with a
composer.lock beside composer.json, composer install does not fire pre/post-update-cmd: marked
" [CONDITIONAL: only on composer update; composer.lock present]". config.lock = false makes Composer "ignore it if one
is present" (06-config.md), so no mark then. A lock in another folder doesn't count. Exit codes do not change."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
def cj(ev, **extra):
    return json.dumps({"name": "a/b", "require": {}, "scripts": {ev: ["touch /tmp/hc"]}, **extra})
LOCK = json.dumps({"_readme": ["lock"], "content-hash": "0", "packages": [], "packages-dev": []})
M = "CONDITIONAL: only on composer update; composer.lock present"
CASES = [  # (name, files, label, expected substring or None for "no CONDITIONAL")
    ("post-update + lock", {"composer.json": cj("post-update-cmd"), "composer.lock": LOCK}, "post-update-cmd", M),
    ("pre-update + lock", {"composer.json": cj("pre-update-cmd"), "composer.lock": LOCK}, "pre-update-cmd", M),
    ("post-update, no lock", {"composer.json": cj("post-update-cmd")}, "post-update-cmd", None),
    ("post-install + lock", {"composer.json": cj("post-install-cmd"), "composer.lock": LOCK}, "post-install-cmd", None),
    ("post-update + lock, config.lock false",
     {"composer.json": cj("post-update-cmd", config={"lock": False}), "composer.lock": LOCK}, "post-update-cmd", None),
    ("post-update, lock only in a subfolder",
     {"composer.json": cj("post-update-cmd"), "sub/composer.lock": LOCK}, "post-update-cmd", None),
    ("post-autoload-dump + lock", {"composer.json": cj("post-autoload-dump"), "composer.lock": LOCK},
     "post-autoload-dump", None),
]
fails = 0
for name, files, label, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        for fn, txt in files.items():
            os.makedirs(os.path.dirname(os.path.join(d, fn)), exist_ok=True)
            open(os.path.join(d, fn), "w").write(txt)
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        out = r.stdout
        ok = label in out and r.returncode == 1 and (
            ("CONDITIONAL" not in out) if want is None else (want in out and "(1 conditional)" in out))
        if not ok:
            fails += 1
            print(f"FAIL {name}: want {want!r}, rc {r.returncode}\n{out}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
