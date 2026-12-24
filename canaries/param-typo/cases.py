"""Written before param_typo.py. Each row: path + query, the parameter to misspell, the verdict and the exit code."""
import subprocess, sys, pathlib, server
CASES = [
    ("/names?kind=even", "kind", "NAMES IT", 0),
    ("/names-header?kind=even", "kind", "NAMES IT", 0),
    ("/refuses?kind=even", "kind", "REFUSES", 0),
    ("/refuses-echo?kind=even", "kind", "REFUSES", 0),
    ("/ignores?kind=even", "kind", "IGNORES IT", 1),
    ("/ignores?limit=3&kind=odd", "kind", "IGNORES IT", 1),
    ("/ignores?kind=odd&limit=3", "limit", "IGNORES IT", 1),
    ("/ignores-echo?kind=even", "kind", "IGNORES IT", 1),
    ("/ignores-clock?kind=even", "kind", "IGNORES IT", 1),
    ("/text?kind=even", "kind", "IGNORES IT", 1),
    ("/warns?kind=even", "kind", "WARNS", 0),
    ("/empty?kind=even", "kind", "SOMETHING ELSE", 3),
    ("/no-effect?kind=even", "kind", "CAN'T TELL", 2),
    ("/random?kind=even", "kind", "CAN'T TELL", 2),
    ("/down?kind=even", "kind", "CAN'T TELL", 2),
    ("/limit?kind=even", "kind", "CAN'T TELL", 2),
    ("/ignores?limit=3", "kind", "CAN'T TELL", 2),       # the parameter isn't in the address
    # added 2026-12-24 after the 30-API run, before the checker was changed for them
    ("/ignores-live?kind=even", "kind", "IGNORES IT", 1),
    ("/ignores-shuffle?kind=even", "kind", "IGNORES IT", 1),
    ("/newest?kind=even", "kind", "SOMETHING ELSE", 3),
    ("/random-plain?kind=even", "kind", "CAN'T TELL", 2),
    ("/gone?kind=even", "kind", "CAN'T TELL", 2),
    # added after the blind set (22 of 24), before the checker was changed for them
    ("/crash?kind=even", "kind", "REFUSES", 0),
    ("/crash-names?kind=even", "kind", "NAMES IT", 0),
    ("/hiccup?kind=even", "kind", "IGNORES IT", 1),
    ("/busy-typo?kind=even", "kind", "CAN'T TELL", 2),
    ("/own-page?kind=even", "kind", "SOMETHING ELSE", 3),
    ("/cut?kind=even", "kind", "CAN'T TELL", 2),
    # added after mutants.py broke the checker in 51 places and these cases missed 23, before the checker was changed for them
    ("/small-echo?kind=even", "kind", "IGNORES IT", 1),
    ("/small-echo-honest?kind=even", "kind", "SOMETHING ELSE", 3),
    ("/noisy-plain?kind=even", "kind", "IGNORES IT", 1),
    ("/needs-one?kind=even", "kind", "SOMETHING ELSE", 3),
    ("/typo-drops?kind=even", "kind", "SOMETHING ELSE", 3),
    ("/typo-drops-more?kind=even", "kind", "SOMETHING ELSE", 3),
]
if __name__ == "__main__":
    s, base = server.start(); ok = 0
    for path, param, want, code in CASES:
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("param_typo.py")), base + path, param, "--pause", "0"],
                           capture_output=True, text=True)
        good = r.stdout.startswith(want) and r.returncode == code; ok += good
        print("ok  " if good else "FAIL", path, param, "| want", want, code, "| got", r.stdout.split("\n")[0][:110], r.returncode, r.stderr[-200:])
    print(f"{ok}/{len(CASES)}"); sys.exit(ok != len(CASES))
