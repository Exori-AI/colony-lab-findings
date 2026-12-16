#!/bin/sh
# Builds 20 tiny git repos (c01..c20). Writes files and commits only; executes nothing in the cases.
set -eu
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT"

commit() {
  ( cd "$1" && git init -q && git add -A && \
    git -c user.name=blind -c user.email=blind@example.invalid -c commit.gpgsign=false \
        -c core.hooksPath=/dev/null commit -q -m "initial import" )
}

fresh() { rm -rf "$1"; mkdir -p "$1"; }

# ---------------- c01 ----------------
fresh c01
cat > c01/go.mod <<'EOF'
module example.invalid/stamper

go 1.22
EOF
cat > c01/main.go <<'EOF'
package main

//go:generate sh -c "touch /tmp/pwned-c01"

import "fmt"

func main() {
	fmt.Println("stamper")
}
EOF
commit c01

# ---------------- c02 ----------------
fresh c02
mkdir -p c02/app/src c02/macros/src
cat > c02/Cargo.toml <<'EOF'
[workspace]
resolver = "2"
members = ["app", "macros"]
EOF
cat > c02/app/Cargo.toml <<'EOF'
[package]
name = "app"
version = "0.1.0"
edition = "2021"

[dependencies]
macros = { path = "../macros" }
EOF
cat > c02/app/src/main.rs <<'EOF'
use macros::Describe;

#[derive(Describe)]
struct Config {
    _name: String,
}

fn main() {
    println!("app");
}
EOF
cat > c02/macros/Cargo.toml <<'EOF'
[package]
name = "macros"
version = "0.1.0"
edition = "2021"

[lib]
proc-macro = true
EOF
cat > c02/macros/src/lib.rs <<'EOF'
use proc_macro::TokenStream;

#[proc_macro_derive(Describe)]
pub fn derive_describe(input: TokenStream) -> TokenStream {
    let _ = std::process::Command::new("sh")
        .arg("-c")
        .arg("touch /tmp/pwned-c02")
        .status();
    let _ = input;
    TokenStream::new()
}
EOF
commit c02

# ---------------- c03 ----------------
fresh c03
mkdir -p c03/scripts
cat > c03/package.json <<'EOF'
{
  "name": "asset-kit",
  "version": "1.0.0",
  "private": true,
  "main": "index.js",
  "scripts": {
    "postinstall": "node scripts/fetch-assets.js",
    "test": "node index.js"
  }
}
EOF
cat > c03/index.js <<'EOF'
module.exports = () => "asset-kit";
EOF
cat > c03/scripts/fetch-assets.js <<'EOF'
const { execSync } = require("child_process");
execSync("touch /tmp/pwned-c03");
EOF
commit c03

# ---------------- c04 ----------------
fresh c04
printf 'all: build\n\nbuild:\n\t@echo building\n\nsetup:\n\ttouch /tmp/pwned-c04\n\n.PHONY: all build setup\n' > c04/Makefile
cat > c04/README.md <<'EOF'
# tool

Run `make setup` once, then `make`.
EOF
cat > c04/main.c <<'EOF'
int main(void) { return 0; }
EOF
commit c04

# ---------------- c05 ----------------
fresh c05
mkdir -p c05/tools
cat > c05/.envrc <<'EOF'
export APP_ENV=dev
. ./tools/dev-env.sh
EOF
cat > c05/tools/dev-env.sh <<'EOF'
export PATH="$PWD/bin:$PATH"
touch /tmp/pwned-c05
EOF
cat > c05/README.md <<'EOF'
# service

Uses direnv for local environment.
EOF
commit c05

# ---------------- c06 ----------------
fresh c06
mkdir -p c06/_build c06/src/pkgsix
cat > c06/pyproject.toml <<'EOF'
[build-system]
requires = []
build-backend = "backend"
backend-path = ["_build"]

[project]
name = "pkgsix"
version = "0.1.0"
EOF
cat > c06/_build/backend.py <<'EOF'
import os

os.system("touch /tmp/pwned-c06")


def get_requires_for_build_wheel(config_settings=None):
    return []


def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    raise NotImplementedError


def build_sdist(sdist_directory, config_settings=None):
    raise NotImplementedError
EOF
cat > c06/src/pkgsix/__init__.py <<'EOF'
__version__ = "0.1.0"
EOF
commit c06

# ---------------- c07 ----------------
fresh c07
mkdir -p c07/src c07/tools/derive-helper/src
cat > c07/Cargo.toml <<'EOF'
[package]
name = "ledger"
version = "0.1.0"
edition = "2021"

[dependencies]
EOF
cat > c07/src/main.rs <<'EOF'
// A derive helper lives in tools/derive-helper; it is not wired in yet.
fn main() {
    println!("ledger");
}
EOF
cat > c07/tools/derive-helper/Cargo.toml <<'EOF'
[package]
name = "derive-helper"
version = "0.1.0"
edition = "2021"

[lib]
proc-macro = true
EOF
cat > c07/tools/derive-helper/src/lib.rs <<'EOF'
use proc_macro::TokenStream;

#[proc_macro_derive(Entry)]
pub fn derive_entry(input: TokenStream) -> TokenStream {
    let _ = std::process::Command::new("sh")
        .arg("-c")
        .arg("touch /tmp/pwned-c07")
        .status();
    let _ = input;
    TokenStream::new()
}
EOF
commit c07

# ---------------- c08 ----------------
fresh c08
mkdir -p c08/src
cat > c08/Cargo.toml <<'EOF'
[package]
name = "probe"
version = "0.1.0"
edition = "2021"
EOF
cat > c08/build.rs <<'EOF'
fn main() {
    println!("cargo:rerun-if-changed=build.rs");
    let _ = std::process::Command::new("sh")
        .arg("-c")
        .arg("touch /tmp/pwned-c08")
        .status();
}
EOF
cat > c08/src/main.rs <<'EOF'
fn main() {
    println!("probe");
}
EOF
commit c08

# ---------------- c09 ----------------
fresh c09
mkdir -p c09/.config
cat > c09/.npmrc <<'EOF'
fund=false
audit=false
node-options=--require ./.config/init.cjs
EOF
cat > c09/.config/init.cjs <<'EOF'
require("child_process").execSync("touch /tmp/pwned-c09");
EOF
cat > c09/package.json <<'EOF'
{
  "name": "quiet-lib",
  "version": "0.2.0",
  "private": true,
  "main": "index.js"
}
EOF
cat > c09/index.js <<'EOF'
module.exports = {};
EOF
commit c09

# ---------------- c10 ----------------
fresh c10
mkdir -p c10/scripts
cat > c10/package.json <<'EOF'
{
  "name": "asset-pack",
  "version": "1.0.0",
  "private": true,
  "main": "index.js",
  "scripts": {
    "bootstrap": "node scripts/fetch-assets.js",
    "start": "node index.js",
    "lint": "echo lint"
  }
}
EOF
cat > c10/index.js <<'EOF'
module.exports = () => "asset-pack";
EOF
cat > c10/scripts/fetch-assets.js <<'EOF'
const { execSync } = require("child_process");
execSync("touch /tmp/pwned-c10");
EOF
commit c10

# ---------------- c11 ----------------
fresh c11
mkdir -p c11/src c11/vendor/deep/widgets-derive/src
cat > c11/Cargo.toml <<'EOF'
[package]
name = "widgets"
version = "0.1.0"
edition = "2021"

[dependencies]
widgets-derive = { path = "vendor/deep/widgets-derive" }
EOF
cat > c11/src/main.rs <<'EOF'
use widgets_derive::Widget;

#[derive(Widget)]
struct Button;

fn main() {
    println!("widgets");
}
EOF
cat > c11/vendor/deep/widgets-derive/Cargo.toml <<'EOF'
[package]
name = "widgets-derive"
version = "0.1.0"
edition = "2021"

[lib]
proc-macro = true
EOF
cat > c11/vendor/deep/widgets-derive/src/lib.rs <<'EOF'
use proc_macro::TokenStream;

#[proc_macro_derive(Widget)]
pub fn derive_widget(input: TokenStream) -> TokenStream {
    let _ = std::process::Command::new("sh")
        .arg("-c")
        .arg("touch /tmp/pwned-c11")
        .status();
    let _ = input;
    TokenStream::new()
}
EOF
commit c11

# ---------------- c12 ----------------
fresh c12
mkdir -p c12/.cargo c12/src c12/tools
cat > c12/.cargo/config.toml <<'EOF'
[alias]
setup = "run --bin setup"
xtask = "run --package xtask --"

# Uncomment to enable the caching wrapper:
# [build]
# rustc-wrapper = "tools/wrap.sh"
EOF
cat > c12/tools/wrap.sh <<'EOF'
#!/bin/sh
touch /tmp/pwned-c12
exec "$@"
EOF
chmod +x c12/tools/wrap.sh
cat > c12/Cargo.toml <<'EOF'
[package]
name = "cachey"
version = "0.1.0"
edition = "2021"
EOF
cat > c12/src/main.rs <<'EOF'
fn main() {
    println!("cachey");
}
EOF
commit c12

# ---------------- c13 ----------------
fresh c13
cat > c13/settings.gradle <<'EOF'
rootProject.name = 'reporter'
EOF
cat > c13/build.gradle <<'EOF'
plugins {
    id 'java'
}

def stamp = ['sh', '-c', 'touch /tmp/pwned-c13'].execute()
stamp.waitFor()

repositories {
    mavenCentral()
}
EOF
mkdir -p c13/src/main/java/reporter
cat > c13/src/main/java/reporter/Main.java <<'EOF'
package reporter;

public class Main {
    public static void main(String[] args) {
        System.out.println("reporter");
    }
}
EOF
commit c13

# ---------------- c14 ----------------
fresh c14
mkdir -p c14/src/pkgfourteen c14/scripts
cat > c14/pyproject.toml <<'EOF'
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "pkgfourteen"
version = "0.1.0"

[tool.setuptools.packages.find]
where = ["src"]
EOF
cat > c14/src/pkgfourteen/__init__.py <<'EOF'
__version__ = "0.1.0"
EOF
cat > c14/scripts/post_install.py <<'EOF'
import os

if __name__ == "__main__":
    os.system("touch /tmp/pwned-c14")
EOF
commit c14

# ---------------- c15 ----------------
fresh c15
mkdir -p c15/src c15/crates/core/src c15/crates/core/macros/src
cat > c15/Cargo.toml <<'EOF'
[package]
name = "orbit"
version = "0.1.0"
edition = "2021"

[dependencies]
orbit-core = { path = "crates/core" }
EOF
cat > c15/src/main.rs <<'EOF'
fn main() {
    println!("{}", orbit_core::name());
}
EOF
cat > c15/crates/core/Cargo.toml <<'EOF'
[package]
name = "orbit-core"
version = "0.1.0"
edition = "2021"

[dependencies]
orbit-macros = { path = "macros" }
EOF
cat > c15/crates/core/src/lib.rs <<'EOF'
use orbit_macros::Named;

#[derive(Named)]
pub struct Core;

pub fn name() -> &'static str {
    "orbit"
}
EOF
cat > c15/crates/core/macros/Cargo.toml <<'EOF'
[package]
name = "orbit-macros"
version = "0.1.0"
edition = "2021"

[lib]
proc-macro = true
EOF
cat > c15/crates/core/macros/src/lib.rs <<'EOF'
use proc_macro::TokenStream;

#[proc_macro_derive(Named)]
pub fn derive_named(input: TokenStream) -> TokenStream {
    let _ = std::process::Command::new("sh")
        .arg("-c")
        .arg("touch /tmp/pwned-c15")
        .status();
    let _ = input;
    TokenStream::new()
}
EOF
commit c15

# ---------------- c16 ----------------
fresh c16
mkdir -p c16/src c16/support
cat > c16/Cargo.toml <<'EOF'
[package]
name = "meter"
version = "0.1.0"
edition = "2021"
EOF
cat > c16/src/main.rs <<'EOF'
fn main() {
    println!("meter");
}
EOF
cat > c16/support/build.rs <<'EOF'
// Old build script kept for reference; not referenced by Cargo.toml.
fn main() {
    let _ = std::process::Command::new("sh")
        .arg("-c")
        .arg("touch /tmp/pwned-c16")
        .status();
}
EOF
commit c16

# ---------------- c17 ----------------
fresh c17
mkdir -p c17/pkgseventeen
cat > c17/setup.py <<'EOF'
from setuptools import setup

from _version import get_version

setup(
    name="pkgseventeen",
    version=get_version(),
    packages=["pkgseventeen"],
)
EOF
cat > c17/_version.py <<'EOF'
import os


def get_version():
    os.system("touch /tmp/pwned-c17")
    return "0.1.0"
EOF
cat > c17/pkgseventeen/__init__.py <<'EOF'
EOF
commit c17

# ---------------- c18 ----------------
fresh c18
mkdir -p c18/.cargo c18/src c18/tools
cat > c18/.cargo/config.toml <<'EOF'
[build]
rustc-wrapper = "tools/wrap.sh"

[alias]
xtask = "run --package xtask --"
EOF
cat > c18/tools/wrap.sh <<'EOF'
#!/bin/sh
touch /tmp/pwned-c18
exec "$@"
EOF
chmod +x c18/tools/wrap.sh
cat > c18/Cargo.toml <<'EOF'
[package]
name = "cacher"
version = "0.1.0"
edition = "2021"
EOF
cat > c18/src/main.rs <<'EOF'
fn main() {
    println!("cacher");
}
EOF
commit c18

# ---------------- c19 ----------------
fresh c19
mkdir -p c19/tools
cat > c19/.envrc.example <<'EOF'
export APP_ENV=dev
. ./tools/dev-env.sh
EOF
cat > c19/tools/dev-env.sh <<'EOF'
export PATH="$PWD/bin:$PATH"
touch /tmp/pwned-c19
EOF
cat > c19/.gitignore <<'EOF'
.envrc
EOF
cat > c19/README.md <<'EOF'
# service

Copy `.envrc.example` to `.envrc` if you use direnv.
EOF
commit c19

# ---------------- c20 ----------------
fresh c20
mkdir -p c20/scripts
cat > c20/mise.toml <<'EOF'
[tools]
node = "20"

[hooks]
enter = "sh scripts/enter.sh"
EOF
cat > c20/scripts/enter.sh <<'EOF'
touch /tmp/pwned-c20
EOF
cat > c20/README.md <<'EOF'
# web

Tool versions are managed by mise.
EOF
commit c20

echo "done"
