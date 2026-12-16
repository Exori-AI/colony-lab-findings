#!/usr/bin/env python3
"""--build CONDITIONAL marks for env-var guards (written 16 Dec before the code). A Nix shellHook whose whole body is
`if [ -n "$X" ]; then ... fi`, or a gemspec whose only commands sit inside `if ENV["X"] ... end`, runs nothing unless X
is set. Marked " [CONDITIONAL: runs only if $X is set]" when X is not a commonly set variable (HOME, CI, ...) and the
repo does not set X itself (the file, or an .envrc beside it). Anything outside the guard keeps the entry unmarked.
Exit codes do not change. Nothing is executed."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
def flake(body, extra=""):
    return ('{ outputs = { self, nixpkgs }: let pkgs = nixpkgs.legacyPackages.x86_64-linux; in {\n'
            '  devShells.x86_64-linux.default = pkgs.mkShell {\n' + extra + "    shellHook = ''\n" + body +
            "    '';\n  };\n}; }\n")
G = 'if [ -n "$EXTRA_SETUP" ]; then\n      touch /tmp/hc\n    fi\n'
def gem(pre, post=""):
    return ('require_relative "lib/x/version"\n' + pre + '\nGem::Specification.new do |spec|\n  spec.name = "x"\n'
            '  spec.version = "0.1.0"\n' + post + 'end\n')
R = 'if ENV["EXTRA_SETUP"]\n  system("touch", "/tmp/hc")\nend\n'
M = "CONDITIONAL: runs only if $EXTRA_SETUP is set"
CASES = [  # (name, files, label, expected substring or None for "no CONDITIONAL")
    ("nix guarded", {"flake.nix": flake(G)}, "Nix shellHook", M),
    ("nix ${X:-} form", {"flake.nix": flake(G.replace('"$EXTRA_SETUP"', '"${EXTRA_SETUP:-}"'))}, "Nix shellHook", M),
    ("nix [[ ]] form", {"flake.nix": flake(G.replace('[ -n "$EXTRA_SETUP" ]', '[[ -n "$EXTRA_SETUP" ]]'))},
     "Nix shellHook", M),
    ("nix unguarded line too", {"flake.nix": flake("    echo hi\n" + G)}, "Nix shellHook", None),
    ("nix guard on CI", {"flake.nix": flake(G.replace("EXTRA_SETUP", "CI"))}, "Nix shellHook", None),
    ("nix var set by mkShell", {"flake.nix": flake(G, '    EXTRA_SETUP = "1";\n')}, "Nix shellHook", None),
    ("nix var set by .envrc", {"flake.nix": flake(G), ".envrc": "export EXTRA_SETUP=1\nuse flake\n"},
     "Nix shellHook", None),
    ("nix -z guard", {"flake.nix": flake(G.replace("-n", "-z"))}, "Nix shellHook", None),
    ("gem guarded", {"Gemfile": 'source "https://rubygems.org"\ngemspec\n', "x.gemspec": gem(R)}, "Ruby gemspec", M),
    ("gem system outside", {"Gemfile": 'source "https://rubygems.org"\ngemspec\n',
                            "x.gemspec": gem(R + 'system("id")\n')}, "Ruby gemspec", None),
    ("gem backticks in spec", {"Gemfile": 'source "https://rubygems.org"\ngemspec\n',
                               "x.gemspec": gem(R, '  spec.files = `git ls-files`.split\n')}, "Ruby gemspec", None),
    ("gem unless guard", {"Gemfile": 'source "https://rubygems.org"\ngemspec\n',
                          "x.gemspec": gem(R.replace("if ENV", "unless ENV"))}, "Ruby gemspec", None),
    ("gem guard on HOME", {"Gemfile": 'source "https://rubygems.org"\ngemspec\n',
                           "x.gemspec": gem(R.replace("EXTRA_SETUP", "HOME"))}, "Ruby gemspec", None),
    ("gem no guard, plain", {"Gemfile": 'source "https://rubygems.org"\ngemspec\n', "x.gemspec": gem("")},
     "Ruby gemspec", None),
]
fails = 0
for name, files, label, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        for fn, txt in files.items():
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
