"""Score run bl RESULT files against PREDICTION-bl-pulltrust.txt (frozen 1fa806b)."""
import re, sys, glob
pred = {"U": ("-", "no", "yes"), "PT2": ("MARKER no dialog no", "yes", "no")}  # (launch1, launch2 MARKER, dialog)
hits = total = void = 0
for f in sorted(glob.glob("RESULT-bl-pulltrust-*.txt")):
    for line in open(f):
        m = re.match(r"(U|PT2) rep(\d) \| launch1 (.*?) \| launch2 MARKER (\w+) \| trust dialog (\w+)", line)
        if not m: continue
        c, rep, l1, mk, dl = m.groups(); p = pred[c]
        if c == "PT2" and not l1.startswith("MARKER no"): void += 1; print(f, c, rep, "VOID launch1", l1); continue
        ok = (mk, dl) == p[1:]; total += 1; hits += ok
        print(f.split("-")[3], c, "rep" + rep, "MARKER", mk, "dialog", dl, "HIT" if ok else "MISS")
print(f"bl: {hits}/{total} cells as predicted, {void} void")
