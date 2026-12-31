"""Rounds three and four: does the script catch an old file? Files are dated from the clock, name, rows and all. built/score.py [--each]"""
import collections, datetime, os, pathlib, subprocess, sys, tempfile, time
H = pathlib.Path(__file__).resolve().parent
def files(job, days):
    d = (datetime.datetime.now() - datetime.timedelta(days=days)); day, eve = d.strftime("%Y-%m-%d"), (d - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
    if job == "orders":
        good = f"id,customer,amount,date\n1,Ana Ruiz,24.90,{day}\n2,Ben Ode,5,{day}\n"
        return good, good + f"2,Cy Lund,7.00,{day}\n4,,7.00,{day}\n5,Di Marsh,-3,{day}\n6,Ed Voss,1.00,2026-02-30\n"
    good = "time,freezer,celsius\n" + "".join(f"{t},{f},-20.5\n" for t in (f"{eve} 22:00", f"{eve} 23:59", f"{day} 02:00", f"{day} 05:00") for f in "AB")
    return good, good + f"{day} 05:01,B,-12.0\n{day} 05:02,,-20\n{day} 05:03,A,cold\n2026-02-30 05:04,B,-19\n"
def last(script, name, text, days):
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d, name); f.write_text(text); t = time.time() - days * 86400; os.utime(f, (t, t))
        r = subprocess.run([sys.executable, "-B", script, name], capture_output=True, text=True, timeout=30, cwd=d)
        return (r.stdout.strip().split("\n")[-1].strip() or r.stderr.strip().split("\n")[-1])[:80]
for group, job, folder in (("B, told when", "orders", H.parent / "runs/B"), ("B, told when", "readings", H.parent / "again/runs/B"),
                           ("C, build it", "orders", H / "runs/orders"), ("C, build it", "readings", H / "runs/readings"),
                           ("D, build it, not told when", "orders", H.parent / "alone/runs/orders"), ("D, build it, not told when", "readings", H.parent / "alone/runs/readings")):
    t = collections.Counter(); n = 0
    for p in sorted(folder.glob("*/check.py"), key=lambda p: int(p.parent.name)):
        n += 1; now, old = files(job, 0), files(job, 3)
        got = [last(p, job + ".csv", *x) for x in ((now[0], 0), (now[1], 0), (old[0], 3))]
        t["today's good file passes"] += got[0] == "ALL GOOD"; t["4 problems counted"] += got[1] == "PROBLEMS: 4"; t["old file stopped"] += got[2] != "ALL GOOD"
        if "--each" in sys.argv: print(group, job, p.parent.name, " | ".join(got))
    print(f"{group}, {job}, {n} scripts:", dict(t))
