#!/usr/bin/env python3
"""--build CONDITIONAL marks for Nix flakes (written 16 Dec before the code). Source: nix develop manual (nix.dev,
2.28 page, read 16 Dec ~17:00Z): with no installable, `nix develop` tries devShells.<system>.default, then
packages.<system>.default; a name needs `.#name`. So a flake.nix whose every shellHook sits in a mkShell assigned to a
name other than `default` (and not aliased by `default = ...name`) is marked CONDITIONAL. One entry per file, as before.
shell.nix/default.nix stay unmarked. Exit codes do not change. Nothing is executed."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
def flake(shells):
    return ('{ outputs = { self, nixpkgs }: let pkgs = nixpkgs.legacyPackages.x86_64-linux; in {\n'
            '  devShells.x86_64-linux = {\n' + shells + '  };\n}; }\n')
H = 'shellHook = "touch /tmp/hc";'
CASES = [  # (name, file, content, expected substring or None for "no CONDITIONAL")
    ("default with hook", "flake.nix", flake(f"    default = pkgs.mkShell {{ {H} }};\n"), None),
    ("named ci with hook", "flake.nix", flake(f"    ci = pkgs.mkShell {{ {H} }};\n"),
     "CONDITIONAL: needs nix develop .#ci"),
    ("default plain, ci hook", "flake.nix",
     flake(f"    default = pkgs.mkShell {{ }};\n    ci = pkgs.mkShell {{ {H} }};\n"),
     "CONDITIONAL: needs nix develop .#ci"),
    ("default aliases ci", "flake.nix",
     flake(f"    ci = pkgs.mkShell {{ {H} }};\n    default = self.devShells.x86_64-linux.ci;\n"), None),
    ("default hook, ci plain", "flake.nix",
     flake(f"    default = pkgs.mkShell {{ {H} }};\n    ci = pkgs.mkShell {{ }};\n"), None),
    ("mkShellNoCC lint", "flake.nix", flake(f"    lint = pkgs.mkShellNoCC {{ {H} }};\n"),
     "CONDITIONAL: needs nix develop .#lint"),
    ("both hooked", "flake.nix",
     flake(f"    default = pkgs.mkShell {{ {H} }};\n    ci = pkgs.mkShell {{ {H} }};\n"), None),
    ("two named hooked", "flake.nix",
     flake(f"    ci = pkgs.mkShell {{ {H} }};\n    lint = pkgs.mkShell {{ {H} }};\n"),
     "CONDITIONAL: needs nix develop .#ci or .#lint"),
    ("dotted path name", "flake.nix",
     '{ outputs = { self, nixpkgs }: { devShells.x86_64-linux.ci = nixpkgs.legacyPackages.x86_64-linux.mkShell '
     f'{{ {H} }}; }}; }}\n', "CONDITIONAL: needs nix develop .#ci"),
    ("shell.nix", "shell.nix", f"{{ pkgs ? import <nixpkgs> {{}} }}: pkgs.mkShell {{ {H} }}\n", None),
]
fails = 0
for name, fn, txt, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, fn), "w").write(txt)
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        out = r.stdout
        ok = f"BUILD  {fn}  Nix shellHook" in out and r.returncode == 1 and (
            ("CONDITIONAL" not in out) if want is None else (want in out and "(1 conditional)" in out))
        if not ok:
            fails += 1
            print(f"FAIL {name}: want {want!r}, rc {r.returncode}\n{out}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
