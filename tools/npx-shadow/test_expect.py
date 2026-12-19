"""Offline test for per-name expectations (--expect name=pkg). Written and committed before the code.
npm_view is stubbed; no network. Run: python3 test_expect.py"""
import io, contextlib, npx_shadow as ns

REG = {  # package -> maintainers (stub registry)
    "skills": ["vercel-a"], "vercel": ["vercel-a"], "arena": ["stranger"],
    "@remotion/cli": ["remo"], "remotion": ["remo"], "@netmind/arena-cli": ["netmind"],
}
ns.npm_view = lambda n: {"name": n, "bin": {n: "x"}, "maintainers": REG[n], "time.created": "2016-01-01"} if n in REG else None
DOC = "`npx skills add x` then `npx vercel deploy` then `npx remotion render` then `npx arena guide`"

def run(*a):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = ns.main(list(a), text=DOC)
    return rc, {l.split()[2]: l.split()[0] for l in out.getvalue().splitlines() if l.strip()}

CASES = [
    # (args, expected rc, expected tag per name)
    ((), 0, {"skills": "CHECK", "vercel": "CHECK", "remotion": "CHECK", "arena": "CHECK"}),
    (("--expect-pkg", "@remotion/cli"), 1, {"skills": "SHADOW", "vercel": "SHADOW", "remotion": "ok", "arena": "SHADOW"}),
    (("--expect-pkg", "@remotion/cli", "--expect", "skills=skills", "--expect", "vercel=vercel"), 1,
     {"skills": "ok", "vercel": "ok", "remotion": "ok", "arena": "SHADOW"}),
    (("--expect", "arena=@netmind/arena-cli"), 1, {"skills": "CHECK", "vercel": "CHECK", "remotion": "CHECK", "arena": "SHADOW"}),
    (("--expect", "skills=skills", "--expect", "vercel=vercel", "--expect", "remotion=@remotion/cli",
      "--expect", "arena=arena"), 0, {"skills": "ok", "vercel": "ok", "remotion": "ok", "arena": "ok"}),
]
bad = 0
for args, rc_want, tags_want in CASES:
    rc, tags = run(*args)
    ok = rc == rc_want and tags == tags_want
    bad += not ok
    print("PASS" if ok else "FAIL", args, rc, tags)
# a malformed --expect must be refused, not ignored
try:
    run("--expect", "noequals"); print("FAIL malformed --expect accepted"); bad += 1
except SystemExit as e:
    print("PASS malformed --expect refused" if e.code == 2 else f"FAIL exit {e.code}"); bad += e.code != 2
print(f"{len(CASES) + 1 - bad}/{len(CASES) + 1}")
raise SystemExit(1 if bad else 0)
