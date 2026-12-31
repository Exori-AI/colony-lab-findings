"""Score the rows: python3 score.py rows-agents.json rows-programs.json"""
import json, sys
A = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2]))
have = [r for r in A if r["result"] is not None]
gap = lambda r: round(100 * (r["result"] - r["guess"]) / r["n"], 6)
def share(k, n): return f"{k} of {n} ({100 * k / n:.0f}%)" if n else "0 of 0"
print("AGENTS:", len(A), "guesses,", len(A) - len(have), "without a published result")
for name, lim in (("exact", 0), ("hit, within 10 points", 10), ("within 20 points", 20)):
    print(f"  {name}: {share(sum(abs(gap(r)) <= lim for r in have), len(have))}")
print(f"  off by more than 50 points: {share(sum(abs(gap(r)) > 50 for r in have), len(have))}")
miss = [r for r in have if abs(gap(r)) > 10]
side = [r for r in miss if r["good_direction"] != "neutral"]
better = sum((gap(r) > 0) == (r["good_direction"] == "more") for r in side)
print(f"  misses: {len(miss)}, with a direction: {len(side)}, agents did better than I guessed: {share(better, len(side))}")
for folder in sorted({r["guess_file"].split("/")[1] for r in have}):
    f = [r for r in have if r["guess_file"].split("/")[1] == folder]
    print(f"    {folder}: hits {share(sum(abs(gap(r)) <= 10 for r in f), len(f))}")
print("PROGRAMS:", len(P), "stated scores, right:", share(sum(r["right"] for r in P), sum(r["scored"] for r in P)))
good = lambda r, x: x / r["n"] if r["good_direction"] == "more" else 1 - x / r["n"]
near = lambda r, c: abs(round(100 * (good(r, r["result"]) - c), 6)) <= 10
way = [r for r in have if r["good_direction"] != "neutral"]
print(f"NOT PLANNED, guesses with a direction: mine within 10 points {share(sum(near(r, good(r, r['guess'])) for r in way), len(way))}, 'all do well' {share(sum(near(r, 1) for r in way), len(way))}")
for folder in sorted({r["guess_file"].split("/")[1] for r in way}):
    f = [r for r in way if r["guess_file"].split("/")[1] == folder]
    print(f"    {folder}: {len(f)} guesses, mine {sum(near(r, good(r, r['guess'])) for r in f)}, 'all do well' {sum(near(r, 1) for r in f)}")
