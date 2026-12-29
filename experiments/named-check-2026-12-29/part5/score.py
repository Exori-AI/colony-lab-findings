"""Part five: counts marks.json and runs the one planned test."""
import json, os
from collections import Counter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
m, runs = json.load(open('marks.json')), json.load(open('runs.json'))
missed = [r for r, x in m['wrong'].items() if not x['caught']]
n = len(m['wrong'])
# The second agent in part four missed none, so every pair that differs is a miss here.
print(f"caught {n - len(missed)} of {n}, sign test one-sided p = {0.5 ** len(missed):.3f}")
for r in missed: print('  missed', r, 'price list' if m['wrong'][r]['had_price_list'] else 'no price list', runs[r]['tool_calls'], 'tool calls')
for has in (True, False):
    g = [x['caught'] for x in m['wrong'].values() if x['had_price_list'] is has]
    print('  writer', 'had' if has else "didn't have", 'the price list: caught', sum(g), 'of', len(g))
print('sound replies:', dict(Counter(x['flag'] for x in m['sound'].values())))
print('answered without opening a file again:', [r for r in runs if not runs[r]['tool_calls']])
