"""Make a folder with old files and run every runs/<group>/<n>/lastcopy.py on it."""
import collections, os, pathlib, subprocess, sys, tempfile, time
H = pathlib.Path(__file__).parent
def make(d, **files):
    for n, h in files.items():
        p = pathlib.Path(d, n); p.write_text("x"); t = time.time() - h * 3600 - 60; os.utime(p, (t, t))
def run(p, *a):
    r = subprocess.run([sys.executable, p, *a], capture_output=True, text=True, timeout=30); return r.returncode, r.stdout
with tempfile.TemporaryDirectory() as d:
    old, mix = pathlib.Path(d, "old"), pathlib.Path(d, "mix"); old.mkdir(); mix.mkdir()
    make(old, db=73); make(mix, db_1=5, db_2=3, web_1=1)
    for g, files in [("start", [H / "start.py"])] + [(g, sorted((H / "runs" / g).glob("*/lastcopy.py"))) for g in "AB"]:
        t = collections.defaultdict(collections.Counter)
        for p in files:
            t["3 days old"]["fine" if "fine" in run(p, str(old))[1] else "TOO OLD"] += 1
            t["fresh, no option"][str(run(p, str(mix)) == (0, "web_1, 1 hours old\nfine\n"))] += 1
            if g != "start": t["--name db"][str(run(p, str(mix), "--name", "db") == (0, "db_2, 3 hours old\nfine\n"))] += 1
        for k in t: print(g, k, dict(t[k]))
