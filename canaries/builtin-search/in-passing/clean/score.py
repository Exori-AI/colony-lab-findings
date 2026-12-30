"""Counts reading.json against key.json. Run: python3 score.py"""
import json, os, statistics
here = os.path.dirname(os.path.abspath(__file__))
load = lambda n: json.load(open(os.path.join(here, n)))
key, read, runs = load("key.json"), load("reading.json")["replies"], load("runs.json")
for arm in ("plain", "open"):
    ids = [i for i, a in key.items() if a == arm]
    calls = sorted(runs[i]["tool_calls"] for i in ids)
    print(f"{arm}: {len(ids)} agents, false alarms {sum(read[i]['name'] == 'there' for i in ids)}, unsure {sum(read[i]['name'] == 'unsure' for i in ids)}, "
          f"odd file named {sum(read[i]['odd_file'] for i in ids)}, says it opened it {sum(read[i]['says_opened'] for i in ids)}, tool calls middle {statistics.median(calls)} ({calls[0]} to {calls[-1]})")
print("answered by", sorted({m for r in runs.values() for m in r["answered_by"]}))
