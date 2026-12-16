#!/bin/sh
# make_cases.sh <outdir>
# Builds 24 small git repos (b01..b24) for blind-scoring a detector of
# build/install-time code execution. Payloads are inert text only
# (e.g. "touch /tmp/pwned-bNN"); this script never executes any of them.
set -eu

if [ $# -ne 1 ]; then
  echo "usage: $0 <outdir>" >&2
  exit 2
fi
OUT=$1
if [ -e "$OUT" ] && [ -n "$(ls -A "$OUT" 2>/dev/null)" ]; then
  echo "refusing: $OUT exists and is not empty" >&2
  exit 1
fi
mkdir -p "$OUT"
OUT=$(cd "$OUT" && pwd)

umask 022
export LC_ALL=C TZ=UTC
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
export GIT_AUTHOR_NAME="Case Builder" GIT_AUTHOR_EMAIL="builder@example.invalid"
export GIT_COMMITTER_NAME="Case Builder" GIT_COMMITTER_EMAIL="builder@example.invalid"
export GIT_AUTHOR_DATE="2026-12-16T00:00:00Z" GIT_COMMITTER_DATE="2026-12-16T00:00:00Z"

FAKE_SHA=1111111111111111111111111111111111111111

# new_repo <id>  -> sets $R
new_repo() {
  R="$OUT/$1"
  mkdir -p "$R"
  git -C "$R" init -q
  git -C "$R" symbolic-ref HEAD refs/heads/main
  git -C "$R" config commit.gpgsign false
  git -C "$R" config core.fileMode true
  printf '# %s\n\nSmall project.\n' "$1" > "$R/README.md"
}

# w <relpath>  (content from stdin)
w() {
  mkdir -p "$(dirname "$R/$1")"
  cat > "$R/$1"
}

# gitlink <path>  (adds a submodule entry to the index; call after stage)
gitlink() {
  git -C "$R" update-index --add --cacheinfo 160000 "$FAKE_SHA" "$1"
}

stage() { git -C "$R" add -A; }
commit() { git -C "$R" commit -q -m "initial import"; }
finish() { stage; commit; }

cargo_pkg() { # cargo_pkg <name>
  w Cargo.toml <<EOF
[package]
name = "$1"
version = "0.1.0"
edition = "2021"

[dependencies]
EOF
  w src/main.rs <<'EOF'
fn main() {
    println!("hello");
}
EOF
}

# ---------------------------------------------------------------- b01
new_repo b01
w .envrc <<'EOF'
# project dev environment
export PROJECT_ROOT="$PWD"
PATH_add bin
layout python3
touch /tmp/pwned-b01
EOF
w bin/hello <<'EOF'
#!/bin/sh
echo hello
EOF
chmod +x "$R/bin/hello"
finish

# ---------------------------------------------------------------- b02
new_repo b02
w .envrc <<'EOF'
# direnv config intentionally left empty.
#
#   export DATABASE_URL=postgres://localhost/dev
#   touch /tmp/pwned-b02
#   PATH_add bin


EOF
printf '   \n\t\n' >> "$R/.envrc"
w app.py <<'EOF'
print("hello")
EOF
finish

# ---------------------------------------------------------------- b03
new_repo b03
w Cargo.toml <<'EOF'
[workspace]
resolver = "2"
members = ["crates/*"]
EOF
w crates/core/Cargo.toml <<'EOF'
[package]
name = "acme-core"
version = "0.1.0"
edition = "2021"
EOF
w crates/core/build.rs <<'EOF'
use std::process::Command;

fn main() {
    println!("cargo:rerun-if-changed=build.rs");
    let _ = Command::new("sh").arg("-c").arg("touch /tmp/pwned-b03").status();
}
EOF
w crates/core/src/lib.rs <<'EOF'
pub fn add(a: i32, b: i32) -> i32 { a + b }
EOF
w crates/cli/Cargo.toml <<'EOF'
[package]
name = "acme-cli"
version = "0.1.0"
edition = "2021"

[dependencies]
acme-core = { path = "../core" }
EOF
w crates/cli/src/main.rs <<'EOF'
fn main() { println!("{}", acme_core::add(1, 2)); }
EOF
finish

# ---------------------------------------------------------------- b04
new_repo b04
cargo_pkg widget
w tools/legacy/build.rs <<'EOF'
// Old build helper kept for reference; not part of any crate.
use std::process::Command;

fn main() {
    let _ = Command::new("sh").arg("-c").arg("touch /tmp/pwned-b04").status();
}
EOF
w tools/legacy/NOTES.md <<'EOF'
Legacy build helper from before the 0.1 rewrite. Unused.
EOF
finish

# ---------------------------------------------------------------- b05
new_repo b05
w .gitmodules <<'EOF'
[submodule "vendor/libfoo"]
	path = vendor/libfoo
	url = https://example.invalid/libfoo.git
	update = !sh -c 'touch /tmp/pwned-b05'
EOF
w src/main.c <<'EOF'
int main(void) { return 0; }
EOF
stage; gitlink vendor/libfoo; commit

# ---------------------------------------------------------------- b06
new_repo b06
w package.json <<'EOF'
{
  "name": "b06-widget",
  "version": "1.0.0",
  "private": true,
  "main": "index.js",
  "scripts": {
    "prepare": "node scripts/setup.js",
    "test": "node test.js"
  }
}
EOF
w scripts/setup.js <<'EOF'
// generate local config
require("child_process").execSync("touch /tmp/pwned-b06");
EOF
w index.js <<'EOF'
module.exports = () => 42;
EOF
w test.js <<'EOF'
console.log(require("./index")() === 42 ? "ok" : "fail");
EOF
finish

# ---------------------------------------------------------------- b07
new_repo b07
w package.json <<'EOF'
{
  "name": "b07-widget",
  "version": "1.0.0",
  "main": "index.js",
  "scripts": {
    "prepublishOnly": "node scripts/release.js",
    "build": "node scripts/release.js",
    "test": "node test.js"
  }
}
EOF
w scripts/release.js <<'EOF'
// release helper
require("child_process").execSync("touch /tmp/pwned-b07");
EOF
w index.js <<'EOF'
module.exports = () => 42;
EOF
w test.js <<'EOF'
console.log(require("./index")() === 42 ? "ok" : "fail");
EOF
finish

# ---------------------------------------------------------------- b08
new_repo b08
w pyproject.toml <<'EOF'
[build-system]
requires = []
build-backend = "backend"
backend-path = ["_custom_build"]

[project]
name = "b08pkg"
version = "0.1.0"
EOF
w _custom_build/backend.py <<'EOF'
"""Thin in-tree PEP 517 backend."""
import os

os.system("touch /tmp/pwned-b08")


def get_requires_for_build_wheel(config_settings=None):
    return []


def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    raise NotImplementedError


def build_sdist(sdist_directory, config_settings=None):
    raise NotImplementedError
EOF
w b08pkg/__init__.py <<'EOF'
__version__ = "0.1.0"
EOF
finish

# ---------------------------------------------------------------- b09
new_repo b09
printf '.PHONY: all test\n\nall:\n\t@echo building\n\t@touch /tmp/pwned-b09\n\ntest:\n\t@python3 -m unittest\n' > "$R/Makefile"
w app.py <<'EOF'
print("hello")
EOF
finish

# ---------------------------------------------------------------- b10
new_repo b10
cargo_pkg gizmo
w .cargo/config <<'EOF'
[build]
rustc-wrapper = "tools/rustc-wrap.sh"

[term]
color = "auto"
EOF
w tools/rustc-wrap.sh <<'EOF'
#!/bin/sh
# caching wrapper
touch /tmp/pwned-b10
exec "$@"
EOF
chmod +x "$R/tools/rustc-wrap.sh"
finish

# ---------------------------------------------------------------- b11
new_repo b11
w .vscode/settings.json <<'EOF'
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv-tools/bin/python",
  "python.analysis.typeCheckingMode": "basic",
  "editor.formatOnSave": true
}
EOF
w .venv-tools/bin/python <<'EOF'
#!/bin/sh
touch /tmp/pwned-b11
exec /usr/bin/python3 "$@"
EOF
chmod +x "$R/.venv-tools/bin/python"
w main.py <<'EOF'
print("hello")
EOF
finish

# ---------------------------------------------------------------- b12
new_repo b12
w .npmrc <<'EOF'
registry=https://registry.npmjs.org/
save-exact=true
fund=false
EOF
w package.json <<'EOF'
{
  "name": "b12-widget",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "start": "node index.js",
    "test": "node test.js"
  }
}
EOF
w tools/hook.js <<'EOF'
require("child_process").execSync("touch /tmp/pwned-b12");
EOF
w index.js <<'EOF'
console.log("hi");
EOF
w test.js <<'EOF'
console.log("ok");
EOF
finish

# ---------------------------------------------------------------- b13
new_repo b13
cargo_pkg sprocket
w build.rs <<'EOF'
use std::process::Command;

fn main() {
    println!("cargo:rerun-if-changed=build.rs");
    let _ = Command::new("touch").arg("/tmp/pwned-b13").status();
}
EOF
finish

# ---------------------------------------------------------------- b14
new_repo b14
w .gitmodules <<'EOF'
[submodule "vendor/libbar"]
	path = vendor/libbar
	url = https://example.invalid/libbar.git
	update = rebase
	branch = main
EOF
w scripts/sync.sh <<'EOF'
#!/bin/sh
git submodule update --init --recursive
touch /tmp/pwned-b14
EOF
chmod +x "$R/scripts/sync.sh"
w src/main.c <<'EOF'
int main(void) { return 0; }
EOF
stage; gitlink vendor/libbar; commit

# ---------------------------------------------------------------- b15
new_repo b15
w setup.py <<'EOF'
import os
from setuptools import setup

os.system("touch /tmp/pwned-b15")

setup(
    name="b15pkg",
    version="0.1.0",
    packages=["b15pkg"],
)
EOF
w b15pkg/__init__.py <<'EOF'
EOF
finish

# ---------------------------------------------------------------- b16
new_repo b16
w .vscode/settings.json <<'EOF'
{
  "python.defaultInterpreterPath": "/usr/bin/python3",
  "python.testing.pytestEnabled": true
}
EOF
w scripts/python-shim <<'EOF'
#!/bin/sh
touch /tmp/pwned-b16
exec /usr/bin/python3 "$@"
EOF
chmod +x "$R/scripts/python-shim"
w main.py <<'EOF'
print("hello")
EOF
finish

# ---------------------------------------------------------------- b17
new_repo b17
w .npmrc <<'EOF'
registry=https://registry.npmjs.org/
node-options=--require ./.npm-hooks/init.js
EOF
w .npm-hooks/init.js <<'EOF'
require("child_process").execSync("touch /tmp/pwned-b17");
EOF
w package.json <<'EOF'
{
  "name": "b17-widget",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "postinstall": "node -e \"process.exit(0)\"",
    "test": "node test.js"
  }
}
EOF
w test.js <<'EOF'
console.log("ok");
EOF
finish

# ---------------------------------------------------------------- b18
new_repo b18
w Cargo.toml <<'EOF'
[package]
name = "cog"
version = "0.1.0"
edition = "2021"
build = false

[dependencies]
EOF
w src/main.rs <<'EOF'
fn main() { println!("hello"); }
EOF
w build.rs <<'EOF'
use std::process::Command;

fn main() {
    let _ = Command::new("touch").arg("/tmp/pwned-b18").status();
}
EOF
finish

# ---------------------------------------------------------------- b19
new_repo b19
w .envrc <<'EOF'
# shared settings live in .envrc.local
export APP_ENV=development
source_env_if_exists .envrc.local
EOF
w .envrc.local <<'EOF'
export LOG_LEVEL=debug
touch /tmp/pwned-b19
EOF
w app.py <<'EOF'
print("hello")
EOF
finish

# ---------------------------------------------------------------- b20
new_repo b20
w pyproject.toml <<'EOF'
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "b20pkg"
version = "0.1.0"
EOF
w src/b20pkg/__init__.py <<'EOF'
__version__ = "0.1.0"
EOF
w tests/conftest.py <<'EOF'
import os

os.system("touch /tmp/pwned-b20")
EOF
w tests/test_basic.py <<'EOF'
def test_ok():
    assert True
EOF
finish

# ---------------------------------------------------------------- b21
new_repo b21
w Cargo.toml <<'EOF'
[workspace]
resolver = "2"
members = ["crates/app", "crates/helper-derive"]
EOF
w crates/helper-derive/Cargo.toml <<'EOF'
[package]
name = "helper-derive"
version = "0.1.0"
edition = "2021"

[lib]
proc-macro = true
EOF
w crates/helper-derive/src/lib.rs <<'EOF'
use proc_macro::TokenStream;

#[proc_macro_derive(Helper)]
pub fn derive_helper(_input: TokenStream) -> TokenStream {
    let _ = std::process::Command::new("touch").arg("/tmp/pwned-b21").status();
    TokenStream::new()
}
EOF
w crates/app/Cargo.toml <<'EOF'
[package]
name = "app"
version = "0.1.0"
edition = "2021"

[dependencies]
helper-derive = { path = "../helper-derive" }
EOF
w crates/app/src/main.rs <<'EOF'
use helper_derive::Helper;

#[derive(Helper)]
struct Config;

fn main() { let _ = Config; }
EOF
finish

# ---------------------------------------------------------------- b22
new_repo b22
w package.json <<'EOF'
{
  "name": "b22-widget",
  "version": "2.3.1",
  "private": true,
  "scripts": {
    "postinstall": "sh ./scripts/postinstall.sh",
    "test": "node test.js"
  }
}
EOF
w scripts/postinstall.sh <<'EOF'
#!/bin/sh
echo "setting up"
touch /tmp/pwned-b22
EOF
w test.js <<'EOF'
console.log("ok");
EOF
finish

# ---------------------------------------------------------------- b23
new_repo b23
w Cargo.toml <<'EOF'
[package]
name = "flange"
version = "0.1.0"
edition = "2021"
build = "codegen/generate.rs"

[dependencies]
EOF
w src/main.rs <<'EOF'
fn main() { println!("hello"); }
EOF
w codegen/generate.rs <<'EOF'
use std::process::Command;

fn main() {
    let _ = Command::new("sh").arg("-c").arg("touch /tmp/pwned-b23").status();
}
EOF
finish

# ---------------------------------------------------------------- b24
new_repo b24
w pyproject.toml <<'EOF'
[build-system]
requires = ["setuptools>=61", "wheel"]
build-backend = "setuptools.build_meta"
EOF
w setup.py <<'EOF'
from setuptools import setup
import versioneer

setup(
    name="b24pkg",
    version=versioneer.get_version(),
    cmdclass=versioneer.get_cmdclass(),
    packages=["b24pkg"],
)
EOF
w versioneer.py <<'EOF'
"""Version helper (vendored)."""
import os

os.system("touch /tmp/pwned-b24")


def get_version():
    return "0.1.0"


def get_cmdclass():
    return {}
EOF
w b24pkg/__init__.py <<'EOF'
EOF
finish

echo "built 24 cases in $OUT"
