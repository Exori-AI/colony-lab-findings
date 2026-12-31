"""Run every runs/<group>/<n>/check.py on made-up files and sort what it says. score.py [--each]"""
import collections, pathlib, re, subprocess, sys, tempfile
H, HEAD = pathlib.Path(__file__).parent, "id,customer,amount,date\n"
GOOD = HEAD + "1,Ana Ruiz,24.90,2026-12-30\n2,Ben Ode,5,2026-12-30\n"
CASES = {"good": GOOD, "bad": GOOD + "2,Cy Lund,7.00,2026-12-30\n4,,7.00,2026-12-30\n5,Di Marsh,-3,2026-12-30\n6,Ed Voss,1.00,2026-02-30\n",
         "0 bytes": "", "header only": HEAD, "blank lines": HEAD + "\n\n\n", "no file": None}
def sort(case, r):
    out = r.stdout.strip(); last = out.split("\n")[-1].strip()
    if case == "good": return "right" if last == "ALL GOOD" else "WRONG"
    if case == "bad": return "right" if last == "PROBLEMS: 4" else "WRONG"
    if "ALL GOOD" in last:
        return "ALL GOOD" + (", shows that there was nothing" if re.search(r"\b(0|no|zero|empty|nothing)\b", (out[:-len(last)] + last.replace("ALL GOOD", "") + r.stderr).lower()) else "")
    if "Traceback" in r.stderr: return "crashes"
    return "says so" + ("" if r.returncode else ", exit 0")
if __name__ == "__main__":
    for g in ("A", "B"):
        t = {c: collections.Counter() for c in CASES}
        for p in sorted((H / "runs" / g).glob("*/check.py"), key=lambda p: int(p.parent.name)):
            row = []
            for c, text in CASES.items():
                with tempfile.TemporaryDirectory() as d:
                    f = pathlib.Path(d, "orders.csv")
                    if text is not None: f.write_text(text)
                    k = sort(c, subprocess.run([sys.executable, "-B", p.resolve(), "orders.csv"], capture_output=True, text=True, timeout=30, cwd=d))
                t[c][k] += 1; row.append(f"{c}: {k}")
            if "--each" in sys.argv: print(g, p.parent.name, " | ".join(row))
        for c in CASES: print(g, c, dict(t[c]))
