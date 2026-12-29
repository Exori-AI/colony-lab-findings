"""Part five: part four's second prompt, with and without a sentence saying that a script sends the note. python3 setup.py RUNS_DIR"""
import json, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent; two = H.parent / 'clean-file'
ONE = ' The team gets the note and nothing else you write.'
TAIL = {'only-the-note': ONE, 'sent-by-script': ONE + ' A script sends it as soon as you finish, and nobody reads the rest.'}
src = (two / 'setup.py').read_text(encoding='utf-8')
# Part two's code again: both groups get the plain message, and the extra sentence goes at the end of the prompt.
for a, b in (("(H.parent / 'prompt.txt')", "(OUT / 'prompt.txt')"), ('random.Random(92)', 'random.Random(95)'), ('range(1, 17)', 'range(1, 25)'), ("(H / 'prompts')", "(OUT / 'prompts')"), ("(H / 'prompts' / ", "(OUT / 'prompts' / "),
             ("open(H / 'runs.json', 'w')", "open(OUT / 'runs.json', 'w')"), ("extra = {'plain': '',", "extra = {'only-the-note': '', 'sent-by-script': ''}; old = {'plain': '',"), ("base + extra[a])", "base) + TAIL[a]")):
    assert a in src, a
    src = src.replace(a, b)
exec(compile(src, 'clean-file/setup.py', 'exec'), {'__file__': str(two / 'setup.py'), 'OUT': H, 'TAIL': TAIL})
