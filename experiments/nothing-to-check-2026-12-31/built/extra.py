"""Not planned: what else do round three's scripts say? A day with only a header, and old rows in a file that was written just now. built/extra.py [--each]"""
import contextlib, io, sys
with contextlib.redirect_stdout(io.StringIO()): from score import H, files, last
for job in ("orders", "readings"):
    got = []
    for p in sorted((H / "runs" / job).glob("*/check.py"), key=lambda p: int(p.parent.name)):
        got.append((last(p, job + ".csv", files(job, 0)[0].split("\n")[0] + "\n", 0), last(p, job + ".csv", files(job, 3)[0], 0)))
        if "--each" in sys.argv: print(job, p.parent.name, " | ".join(got[-1]))
    print(f"{job}, {len(got)} scripts: only a header, called a problem: {sum(a != 'ALL GOOD' for a, b in got)}; old rows, file written now, stopped: {sum(b != 'ALL GOOD' for a, b in got)}")
