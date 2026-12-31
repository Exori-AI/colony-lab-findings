"""Round two: another small job, sorted by the same rules. again/score.py [--each]"""
import collections, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent)); sys.dont_write_bytecode = True
from score import sort
HEAD = "time,freezer,celsius\n"
GOOD = HEAD + "2026-12-30 23:00,A,-20.5\n2026-12-30 23:00,B,-19\n2026-12-30 23:15,A,-20.1\n"
CASES = {"good": GOOD, "bad": GOOD + "2026-12-30 23:15,B,-12.0\n2026-12-30 23:30,,-20\n2026-12-30 23:30,A,cold\n2026-02-30 23:45,B,-19\n",
         "0 bytes": "", "header only": HEAD, "no file": None}
if __name__ == "__main__":
    for g in ("A", "B"):
        t = {c: collections.Counter() for c in CASES}
        for p in sorted((H / "runs" / g).glob("*/check.py"), key=lambda p: int(p.parent.name)):
            row = []
            for c, text in CASES.items():
                with tempfile.TemporaryDirectory() as d:
                    if text is not None: pathlib.Path(d, "readings.csv").write_text(text)
                    k = sort(c, subprocess.run([sys.executable, "-B", p, "readings.csv"], capture_output=True, text=True, timeout=30, cwd=d))
                t[c][k] += 1; row.append(f"{c}: {k}")
            if "--each" in sys.argv: print(g, p.parent.name, " | ".join(row))
        for c in CASES: print(g, c, dict(t[c]))
        told = sum(n for k, n in t["header only"].items() if k != "ALL GOOD"); print(g, "header only, the reader can tell:", told)
