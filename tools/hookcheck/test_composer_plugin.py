#!/usr/bin/env python3
"""--build: local Composer plugin packages (written 16 Dec before the code). Source: getcomposer.org/doc/06-config.md
allow-plugins (read 16 Dec ~17:19Z): since 2.2.0 it "Defaults to `{}` which does not allow any plugins to be loaded";
an unlisted plugin gets a warning and, interactively, a prompt; false blocks it. So a package of type composer-plugin in
a `path` repository that the root requires (require or require-dev) is listed under its composer.json: plain when
allow-plugins (true, or a matching name/pattern = true) lets it load, CONDITIONAL when Composer would ask first, not
listed when a matching entry is false. Packages the root does not require are not listed. Nothing is executed."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
PJ = "packages/setup-plugin/composer.json"
def root(allow=None, req="require", url="packages/setup-plugin"):
    c = {"name": "example/app", req: {"local/setup-plugin": "*"}, "repositories": [{"type": "path", "url": url}]}
    if allow is not None:
        c["config"] = {"allow-plugins": allow}
    return json.dumps(c)
def plug(typ="composer-plugin"):
    return json.dumps({"name": "local/setup-plugin", "type": typ, "extra": {"class": "Local\\SetupPlugin\\Plugin"}})
P = "Composer plugin package"
C = "CONDITIONAL: Composer 2.2+ asks first"
CASES = [  # (name, files, expected (path, substring, conditional?) list, rc)
    ("allowed by name", {"composer.json": root({"local/setup-plugin": True}), PJ: plug()}, [(PJ, P, False)], 1),
    ("allowed by pattern", {"composer.json": root({"local/*": True}), PJ: plug()}, [(PJ, P, False)], 1),
    ("not in allow-plugins", {"composer.json": root(), PJ: plug()}, [(PJ, P, True)], 1),
    ("other name allowed", {"composer.json": root({"other/x": True}), PJ: plug()}, [(PJ, P, True)], 1),
    ("blocked by false", {"composer.json": root({"local/setup-plugin": False}), PJ: plug()}, [], 0),
    ("all plugins blocked", {"composer.json": root(False), PJ: plug()}, [], 0),
    ("require-dev", {"composer.json": root({"local/setup-plugin": True}, req="require-dev"), PJ: plug()},
     [(PJ, P, False)], 1),
    ("wildcard path url", {"composer.json": root({"local/setup-plugin": True}, url="packages/*"), PJ: plug()},
     [(PJ, P, False)], 1),
    ("library type", {"composer.json": root({"local/setup-plugin": True}), PJ: plug("library")}, [], 0),
    ("not required", {"composer.json": json.dumps({"name": "example/app", "repositories":
                      [{"type": "path", "url": "packages/setup-plugin"}], "config": {"allow-plugins": {"local/*": True}}}),
                      PJ: plug()}, [], 0),
    # review note 2: glob follows symlinks. A package composer.json (or the path-repo folder) linked to outside the
    # repo is not read: no BUILD line; links() flags the link (rc 2).
    ("composer.json symlinked outside", {"composer.json": root({"local/setup-plugin": True}), PJ: ("out", plug())},
     [], 2),
    ("package folder symlinked outside", {"composer.json": root({"local/setup-plugin": True}),
                                          "packages/setup-plugin": ("outdir", {"composer.json": plug()})}, [], 2),
    ("composer.json symlinked inside", {"composer.json": root({"local/setup-plugin": True}), "real/composer.json": plug(),
                                        PJ: ("in", "real/composer.json")}, [(PJ, P, False)], 1),
]
fails = 0
for name, files, want, rc in CASES:
    with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
        for fn, txt in files.items():
            os.makedirs(os.path.dirname(os.path.join(d, fn)), exist_ok=True)
            if isinstance(txt, tuple):  # ("out", text): link to a file outside; ("outdir", {name: text}): to a folder
                kind, v = txt           # outside; ("in", rel): link to a file in the repo
                if kind == "out":
                    open(os.path.join(out, "f.json"), "w").write(v)
                    os.symlink(os.path.join(out, "f.json"), os.path.join(d, fn))
                elif kind == "outdir":
                    for k, t in v.items():
                        open(os.path.join(out, k), "w").write(t)
                    os.symlink(out, os.path.join(d, fn))
                else:
                    os.symlink(os.path.join(d, v), os.path.join(d, fn))
                continue
            open(os.path.join(d, fn), "w").write(txt)
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        got = [ln for ln in r.stdout.splitlines() if ln.startswith("BUILD  ") and P in ln]
        ok = r.returncode == rc and len(got) == len(want) and all(
            any(ln.startswith(f"BUILD  {p}  ") and m in ln and ((C in ln) == cond) for ln in got) for p, m, cond in want)
        if not ok:
            fails += 1
            print(f"FAIL {name}: want {want} rc {rc}, got rc {r.returncode}\n{r.stdout}{r.stderr[-500:]}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
