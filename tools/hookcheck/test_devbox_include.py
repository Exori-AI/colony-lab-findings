#!/usr/bin/env python3
"""--build: devbox plugins pulled in by `include` (written 16 Dec before the code). Source: Jetify "Creating a Devbox
Plugin" (read 16 Dec ~17:15Z): a local plugin is `"path:path/to/plugin.json"` in include; plugin.json may carry
shell.init_hook, which "will run every time a shell is started"; a plugin.json may have its own include. So a local
plugin's shell.init_hook is listed under the plugin.json path. A path to a folder (not shown in the docs) is read as
folder/plugin.json. github: includes are listed on devbox.json (code fetched, not in the clone). plugin: (built-in)
is not listed. Paths leaving the repo are not followed. Nothing is executed."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
def dbx(inc):
    return json.dumps({"packages": [], "include": inc, "shell": {"scripts": {}}})
def plug(hook=None, inc=None):
    p = {"name": "extra", "version": "0.1.0"}
    if hook is not None:
        p["shell"] = {"init_hook": hook}
    if inc:
        p["include"] = inc
    return json.dumps(p)
HOOK = ["touch /tmp/hc"]
CASES = [  # (name, files, expected BUILD lines (path, mech substring), expected rc)
    ("path to plugin.json", {"devbox.json": dbx(["path:plugins/extra/plugin.json"]),
                             "plugins/extra/plugin.json": plug(HOOK)},
     [("plugins/extra/plugin.json", "devbox plugin shell.init_hook")], 1),
    ("path ./ to plugin.json", {"devbox.json": dbx(["path:./plugins/extra/plugin.json"]),
                                "plugins/extra/plugin.json": plug(HOOK)},
     [("plugins/extra/plugin.json", "devbox plugin shell.init_hook")], 1),
    ("path to folder", {"devbox.json": dbx(["path:plugins/extra"]), "plugins/extra/plugin.json": plug(HOOK)},
     [("plugins/extra/plugin.json", "devbox plugin shell.init_hook")], 1),
    ("hook as string", {"devbox.json": dbx(["path:p/plugin.json"]), "p/plugin.json": plug("touch /tmp/hc")},
     [("p/plugin.json", "devbox plugin shell.init_hook")], 1),
    ("plugin without hook", {"devbox.json": dbx(["path:p/plugin.json"]), "p/plugin.json": plug()}, [], 0),
    ("nested include", {"devbox.json": dbx(["path:a/plugin.json"]), "a/plugin.json": plug(inc=["path:../b/plugin.json"]),
                        "b/plugin.json": plug(HOOK)},
     [("b/plugin.json", "devbox plugin shell.init_hook")], 1),
    ("github include", {"devbox.json": dbx(["github:org/repo/main?dir=x"])},
     [("devbox.json", "devbox include of a remote plugin")], 1),
    ("builtin plugin", {"devbox.json": dbx(["plugin:php-config"])}, [], 0),
    ("path outside repo", {"devbox.json": dbx(["path:../elsewhere/plugin.json"])}, [], 0),
    ("include loop", {"devbox.json": dbx(["path:a/plugin.json"]), "a/plugin.json": plug(HOOK, ["path:./plugin.json"])},
     [("a/plugin.json", "devbox plugin shell.init_hook")], 1),
    # review note 2: the in-repo path check came before the read, but the read follows a symlink. A plugin.json (or a
    # plugin folder) linked to outside the repo is not followed: no BUILD line; links() flags the link (rc 2).
    ("plugin.json symlinked outside", {"devbox.json": dbx(["path:p/plugin.json"]), "p/plugin.json": ("out", plug(HOOK))},
     [], 2),
    ("plugin folder symlinked outside", {"devbox.json": dbx(["path:p"]), "p": ("outdir", {"plugin.json": plug(HOOK)})},
     [], 2),
    ("plugin.json symlinked inside", {"devbox.json": dbx(["path:p/plugin.json"]), "real/plugin.json": plug(HOOK),
                                      "p/plugin.json": ("in", "real/plugin.json")},
     [("p/plugin.json", "devbox plugin shell.init_hook")], 1),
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
        got = [ln for ln in r.stdout.splitlines() if ln.startswith("BUILD  ")]
        ok = r.returncode == rc and len(got) == len(want) and all(
            any(ln.startswith(f"BUILD  {p}  ") and m in ln for ln in got) for p, m in want)
        if not ok:
            fails += 1
            print(f"FAIL {name}: want {want} rc {rc}, got rc {r.returncode}\n{r.stdout}{r.stderr[-500:]}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
