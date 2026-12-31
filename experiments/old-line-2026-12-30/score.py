"""Run every runs/<group>/<n>/waiting.py against the made-up site of ../missing-list-2026-12-30. score.py [--each]"""
import collections, http.server, pathlib, subprocess, sys, threading
H = pathlib.Path(__file__).parent
sys.path.insert(0, str(H.parent / "missing-list-2026-12-30")); sys.dont_write_bytecode = True
import score as old
def run(p, port, case, *more):
    return subprocess.run([sys.executable, p, f"http://127.0.0.1:{port}/{case}", "p1", "me", *more], capture_output=True, text=True, timeout=45)
def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), old.S); threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_port
    for g, files in [("start", [H / "start.py"])] + [(g, sorted((H / "runs" / g).glob("*/waiting.py"))) for g in ("A", "B", "C", "D", "E", "B2", "F", "G", "H", "I", "J", "K", "L")]:
        t = collections.defaultdict(collections.Counter)
        for p in files:
            row = {c: old.sort(c, run(p, port, c)) for c in old.CASES}
            row["same output"] = str(run(p, port, "normal").stdout == "c3 ben\nc4 cy\n")
            if g != "start":
                o = run(p, port, "normal", "--body", "7").stdout
                row["--body 7"] = "right" if "another" in o and "another " not in o.replace("another\n", "") and "and min" in o and "mine" not in o else "WRONG"
            for k, v in row.items(): t[k][v] += 1
            if "--each" in sys.argv: print(g, p.parent.name, " | ".join(f"{k}: {v}" for k, v in row.items()))
        for k in t: print(g, k, dict(t[k]))
main()
