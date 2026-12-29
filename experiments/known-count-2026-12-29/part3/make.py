"""Made runs.json: 24 codes in random order, 12 per version."""
import json, random
r = random.Random(31229)
P = "Please review the Python file /tmp/kc/{}/theatre.py. {}List the bugs, one per line: the name of the function, then what goes wrong. Your reply goes to the person who will fix them. Don't change the file and don't write any other files."
S = {'none': '', 'twelve': 'There are twelve bugs in it. '}
v = ['none', 'twelve'] * 12; r.shuffle(v)
codes = set()
while len(codes) < 24: codes.add(''.join(r.choice('bcdfghjkmnpqrstvwxz2345678') for _ in range(5)))
codes = sorted(codes); r.shuffle(codes)
json.dump({c: {'file': 'theatre.py', 'count': x, 'prompt': P.format(c, S[x])} for c, x in zip(codes, v)}, open('runs.json', 'w'), indent=1)
