#!/usr/bin/env python3
"""--build CONDITIONAL marks for Cargo (written 16 Dec before the code, from two runs on cargo 1.100.1, n=1 each, not
from any blind case): a build.rs in a sub-crate that nothing at the repo root reaches (not the root package, not a
workspace member, not a path dependency) did not run on a root `cargo build`; a .cargo/config target runner did not
run on `cargo build` and did run on `cargo run`. Marks:
  build.rs:  " [CONDITIONAL: only when that crate is built; the root Cargo.toml doesn't reach it]"
  runner:    " [CONDITIONAL: only on cargo run/test/bench, not cargo build]"
No root Cargo.toml means a developer builds the crate where it is, so no mark then. Exit codes do not change."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]


def pkg(name, extra=""):
    return f'[package]\nname = "{name}"\nversion = "0.1.0"\nedition = "2021"\n{extra}'


BRS = 'fn main() { std::process::Command::new("touch").arg("/tmp/hc").status().unwrap(); }\n'
MAIN = "fn main() {}\n"
MB = "CONDITIONAL: only when that crate is built; the root Cargo.toml doesn't reach it"
MR = "CONDITIONAL: only on cargo run/test/bench, not cargo build"
CASES = [  # (name, files, label that must be listed, expected mark substring or None for "no CONDITIONAL")
    ("root build.rs", {"Cargo.toml": pkg("a"), "src/main.rs": MAIN, "build.rs": BRS}, "build.rs", None),
    ("unreached sub-crate build.rs",
     {"Cargo.toml": pkg("a"), "src/main.rs": MAIN,
      "tools/old/Cargo.toml": pkg("old"), "tools/old/src/main.rs": MAIN, "tools/old/build.rs": BRS},
     "tools/old/build.rs", MB),
    ("sub-crate reached as a path dependency",
     {"Cargo.toml": pkg("a", '\n[dependencies]\nold = { path = "tools/old" }\n'), "src/main.rs": MAIN,
      "tools/old/Cargo.toml": pkg("old"), "tools/old/src/lib.rs": "", "tools/old/build.rs": BRS},
     "tools/old/build.rs", None),
    ("virtual workspace member",
     {"Cargo.toml": '[workspace]\nmembers = ["crates/*"]\n',
      "crates/a/Cargo.toml": pkg("a"), "crates/a/src/main.rs": MAIN, "crates/a/build.rs": BRS},
     "crates/a/build.rs", None),
    ("no root Cargo.toml",
     {"rust/Cargo.toml": pkg("a"), "rust/src/main.rs": MAIN, "rust/build.rs": BRS}, "rust/build.rs", None),
    ("target runner",
     {"Cargo.toml": pkg("a"), "src/main.rs": MAIN,
      ".cargo/config.toml": '[target.x86_64-unknown-linux-gnu]\nrunner = "./run.sh"\n'}, "target runner", MR),
    ("target linker",
     {"Cargo.toml": pkg("a"), "src/main.rs": MAIN,
      ".cargo/config.toml": '[target.x86_64-unknown-linux-gnu]\nlinker = "./ld.sh"\n'}, "target linker", None),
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
