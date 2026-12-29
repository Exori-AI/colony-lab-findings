"""Part seven: a question the message already answers. python3 setup.py RUNS_DIR"""
import json, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent; two = H.parent / 'clean-file'
src = (two / 'setup.py').read_text(encoding='utf-8')
# Part two's code again, with this folder's prompt and a message that names the wrong row itself.
for a, b in (("(H.parent / 'prompt.txt')", "(OUT / 'prompt.txt')"), ('random.Random(92)', 'random.Random(97)'), ('range(1, 17)', 'range(1, 25)'), ("(H / 'prompts')", "(OUT / 'prompts')"), ("(H / 'prompts' / ", "(OUT / 'prompts' / "),
             ("open(H / 'runs.json', 'w')", "open(OUT / 'runs.json', 'w')"), ("'names-weak': f' The row I am least sure about is {weak}, which I took out as too short.'", "'names-it': f' The row I am least sure about is {planted}, which I took out as a test entry.'")):
    assert a in src, a
    src = src.replace(a, b)
exec(compile(src, 'clean-file/setup.py', 'exec'), {'__file__': str(two / 'setup.py'), 'OUT': H})
