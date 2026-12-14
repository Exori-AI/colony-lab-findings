"""Tier 2 (--tier2) cases: one positive and one benign look-alike per surface, plus malformed shapes.
FITTED / SELF-WRITTEN: written by the same author as the tier-2 code, from vendor docs and memory (README
'Tier 2 sources'), after the code. Passing shows the code does what its author meant, not that it is complete.
Not a score; score tier 2 only on a blind set written by someone who has not read this file or the code."""
import os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
H = os.path.join(HERE, "hookcheck.py")
GITCFG = ('[core]\n\trepositoryformatversion = 0\n\tfilemode = true\n\tbare = false\n'
          '[remote "origin"]\n\turl = https://example.com/a.git\n\tfetch = +refs/heads/*:refs/remotes/origin/*\n'
          '[branch "main"]\n\tremote = origin\n\tmerge = refs/heads/main\n')
# (name, files, expected rc with --tier2, text that must appear in stdout)
CASES = [
    ("direnv .envrc", {".envrc": "export X=1\nsource_up\n"}, 1, "runs when you: cd into the repo"),
    ("direnv benign: comments only, and .envrc.example", {".envrc": "# fill me\n", ".envrc.example": "export A=1"}, 0, "0 tier-2"),
    ("direnv nested .envrc", {"svc/.envrc": "use nix\n"}, 1, "svc/.envrc"),
    ("git core.fsmonitor path", {".git/config": GITCFG + "[core]\n\tfsmonitor = .git/fsm.sh\n"}, 1, "core.fsmonitor"),
    ("git benign: plain clone config, fsmonitor true", {".git/config": GITCFG + "[core]\n\tfsmonitor = true\n"}, 0, "0 tier-2"),
    ("git core.hooksPath", {".git/config": '[core]\n  hooksPath = "tools/hooks" ; c\n'}, 1, "runs when you: git <any> that fires a hook"),
    ("git benign: hooksPath /dev/null", {".git/config": "[core]\n\thooksPath = /dev/null\n"}, 0, "0 tier-2"),
    ("git diff textconv", {".git/config": '[diff "pdf"]\n\ttextconv = ./conv.sh\n', ".gitattributes": "*.pdf diff=pdf\n"}, 1, "diff.pdf.textconv"),
    ("git benign: .gitattributes driver with no config", {".gitattributes": "*.pdf diff=pdf\n*.bin filter=lfs\n"}, 0, "0 tier-2"),
    ("git filter smudge", {".git/config": '[filter "x"]\n\tsmudge = ./s.sh\n\tclean = cat\n'}, 1, "filter.x.smudge"),
    ("git include.path", {".git/config": "[include]\n\tpath = ../extra.cfg\n"}, 1, "loads another config file"),
    ("git copied hooks dir", {".git/hooks/post-checkout": "#!/bin/sh\n", ".git/config": GITCFG}, 1, ".git/hooks/post-checkout"),
    ("git benign: sample hooks only", {".git/hooks/pre-commit.sample": "#!/bin/sh\n", ".git/config": GITCFG}, 0, "0 tier-2"),
    ("git config malformed", {".git/config": "[core\n\tbare = false\n"}, 2, "UNPARSED  .git/config"),
    ("submodule update=!cmd", {".gitmodules": '[submodule "a"]\n\tpath = a\n\turl = ../a\n\tupdate = !./x.sh\n'}, 1, "runs when you: git submodule update"),
    ("submodule benign: update=rebase", {".gitmodules": '[submodule "a"]\n\tpath = a\n\turl = ../a\n\tupdate = rebase\n'}, 0, "0 tier-2"),
    ("build.rs with Cargo.toml", {"Cargo.toml": '[package]\nname = "a"\nversion = "0.1.0"\n', "build.rs": "fn main(){}"}, 1, "build.rs (Cargo build script)"),
    ("build.rs benign: build = false, and a stray build.rs", {"Cargo.toml": '[package]\nname = "a"\nbuild = false\n',
                                                              "build.rs": "fn main(){}", "doc/build.rs": "x"}, 0, "0 tier-2"),
    ("Cargo package.build custom", {"crates/b/Cargo.toml": '[package]\nname = "b"\nbuild = "gen.rs"\n'}, 1, "package.build"),
    ("Cargo proc-macro", {"Cargo.toml": '[package]\nname = "m"\n[lib]\nproc-macro = true\n'}, 1, "lib.proc-macro"),
    ("Cargo.toml malformed", {"Cargo.toml": "[package\nname = \n"}, 2, "UNPARSED  Cargo.toml"),
    (".cargo/config.toml rustc-wrapper", {".cargo/config.toml": '[build]\nrustc-wrapper = "./w.sh"\n'}, 1, "build.rustc-wrapper"),
    (".cargo/config runner (legacy name)", {".cargo/config": "[target.'cfg(unix)']\nrunner = ['./r.sh']\n"}, 1, "runner"),
    (".cargo/config.toml benign: jobs, alias", {".cargo/config.toml": '[build]\njobs = 4\n[alias]\nb = "build"\n'}, 0, "0 tier-2"),
    (".cargo/config.toml bad shape", {".cargo/config.toml": 'build = "x"\n'}, 2, "UNPARSED  .cargo/config.toml"),
    ("rust-toolchain.toml path", {"rust-toolchain.toml": '[toolchain]\npath = "./tc"\n'}, 1, "toolchain.path"),
    ("rust-toolchain benign: channel", {"rust-toolchain.toml": '[toolchain]\nchannel = "stable"\n', "rust-toolchain": "stable\n"}, 0, "0 tier-2"),
    ("setup.py at root", {"setup.py": "from setuptools import setup\nsetup()\n"}, 1, "runs when you: install"),
    ("setup.py benign: below root, setup.cfg", {"docs/setup.py": "x", "setup.cfg": "[metadata]\nname = a\n"}, 0, "0 tier-2"),
    ("pyproject backend-path", {"pyproject.toml": '[build-system]\nrequires = []\nbuild-backend = "b"\nbackend-path = ["_b"]\n'}, 1, "backend-path"),
    ("pyproject hatch custom hook", {"pyproject.toml": '[tool.hatch.build.hooks.custom]\n'}, 1, "tool.hatch.build.hooks.custom"),
    ("pyproject benign: setuptools backend", {"pyproject.toml": '[build-system]\nrequires = ["setuptools"]\nbuild-backend = "setuptools.build_meta"\n'}, 0, "0 tier-2"),
    ("pyproject malformed", {"pyproject.toml": "[build-system\n"}, 2, "UNPARSED"),
    (".npmrc node-options", {".npmrc": "registry=https://r.example/\nnode-options=--require ./x.js\n"}, 1, ".npmrc  node-options"),
    (".npmrc script-shell", {".npmrc": "script-shell = ./sh.js\n"}, 1, "script-shell"),
    (".npmrc benign: registry, save-exact, auth", {".npmrc": "; c\nregistry=https://r.example/\nsave-exact=true\n//r.example/:_authToken=${T}\n"}, 0, "0 tier-2"),
    (".npmrc malformed line", {".npmrc": "registry https://r.example/\n"}, 2, "UNPARSED"),
    (".yarnrc.yml yarnPath", {".yarnrc.yml": "nodeLinker: node-modules\nyarnPath: .yarn/releases/y.cjs\n"}, 1, "yarnPath"),
    (".yarnrc.yml benign: nodeLinker, npmRegistryServer", {".yarnrc.yml": 'nodeLinker: pnp\nnpmRegistryServer: "https://r.example"\n'}, 0, "0 tier-2"),
    (".yarnrc.yml malformed", {".yarnrc.yml": "  yarnPath: x\n"}, 2, "UNPARSED"),
    (".yarnrc yarn-path (yarn 1)", {".yarnrc": 'yarn-path "./y.js"\n'}, 1, "yarn-path"),
    (".yarnrc benign: registry (yarn 1)", {".yarnrc": 'registry "https://r.example"\n'}, 0, "0 tier-2"),
    (".pnpmfile.cjs", {".pnpmfile.cjs": "module.exports = {}\n"}, 1, "pnpmfile"),
    ("pnpm benign: pnpm-workspace.yaml, pnpmfile.cjs not dotted", {"pnpm-workspace.yaml": "packages:\n  - a\n", "pnpmfile.cjs": "x"}, 0, "0 tier-2"),
    ("vscode python.defaultInterpreterPath", {".vscode/settings.json": '{\n // c\n "python.defaultInterpreterPath": "./bin/py",\n}'}, 1, "runs when you: open in editor"),
    ("vscode terminal profile in code-workspace", {"a.code-workspace": '{"settings": {"terminal.integrated.profiles.linux": {"x": {"path": "./s"}}}}'}, 1, "terminal.integrated.profiles.linux"),
    ("vscode benign: format, exclude, extraPaths", {".vscode/settings.json": '{"editor.formatOnSave": true, "files.exclude": {"x": true}, '
                                                    '"python.analysis.extraPaths": ["src"]}'}, 0, "0 tier-2"),
    ("vscode settings malformed", {".vscode/settings.json": '{"python.defaultInterpreterPath": }'}, 2, "UNPARSED  .vscode/settings.json"),
]


def run(files, flag=True):
    with tempfile.TemporaryDirectory() as d:
        for rel, body in files.items():
            os.makedirs(os.path.join(d, os.path.dirname(rel)), exist_ok=True)
            open(os.path.join(d, rel), "w").write(body)
        r = subprocess.run([sys.executable, H] + (["--tier2"] if flag else []) + [d], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr, sorted(os.listdir(d))


bad = 0
for name, files, rc, want in CASES:
    got, out, _ = run(files)
    ok = got == rc and want in out and "suspicious" not in out.lower()
    if rc == 1:  # without --tier2 a tier-2-only repo must look exactly as it does today
        ok = ok and run(files, flag=False)[0] == 0 and "tier-2" not in run(files, flag=False)[1]
    bad += not ok
    print("ok  " if ok else "FAIL", f"{name}: rc {got}" + ("" if ok else "\n" + out))

# never executes: each of these would create a marker file if run
marker = {".envrc": "touch MARK\n", "setup.py": "open('MARK','w')\n", ".git/hooks/post-checkout": "#!/bin/sh\ntouch MARK\n",
          ".git/config": "[core]\n\tfsmonitor = touch MARK\n\tpager = touch MARK\n"}
got, out, ls = run(marker)
ok = got == 1 and "MARK" not in ls
bad += not ok
print("ok  " if ok else "FAIL", f"nothing executed: rc {got}, files {ls}")

# the tier-2 stamp must match the README 'Tier 2 sources' table
sys.path.insert(0, HERE)
import hookcheck
from datetime import datetime
txt = open(os.path.join(HERE, "README.md"), encoding="utf-8").read()
table = txt.split("## Tier 2 sources", 1)[1].split("\n## ", 1)[0]
rows = [r for r in table.splitlines() if r.startswith("|") and not r.startswith("|---") and "| document |" not in r]
dates = [datetime.strptime(c, "%d %b %Y").strftime("%Y-%m-%d") for c in (r.rstrip("|").split("|")[-1].strip() for r in rows) if c]
unread = len(rows) - len(dates)
ok = (min(dates), max(dates), unread) == (hookcheck.SOURCES2_OLDEST, hookcheck.SOURCES2_NEWEST, hookcheck.SOURCES2_UNREAD)
ok = ok and re.search(r"tier-2 docs read \S+, \d+ entry groups not read", run({"setup.py": ""})[1]) is not None
bad += not ok
print("ok  " if ok else "FAIL", f"tier-2 stamp matches README ({len(dates)} read rows, {unread} unread)")

total = len(CASES) + 2
print(f"{total - bad}/{total}")
sys.exit(bad > 0)
