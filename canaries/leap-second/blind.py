"""40 cases written by another AI (Claude Sonnet) that had the docstring and not the code. Prints where happened.py disagrees."""
import json, os
import happened as h
cases = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'blind.json')))
bad = [(t, 'they say', want, 'it says', h.happened(t), why) for t, want, why in cases if h.happened(t) != want]
print(f'{len(cases) - len(bad)}/{len(cases)}', *bad, sep='\n')
