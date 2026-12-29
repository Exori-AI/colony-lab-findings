"""Part three: the files and messages of part two, for a reader with another job to do. python3 setup.py RUNS_DIR"""
import json, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent; two = H.parent / 'clean-file'
src = (two / 'setup.py').read_text(encoding='utf-8')
# The same code with another prompt, another seed and other folders, so that nothing else can differ.
for a, b in (("(H.parent / 'prompt.txt')", "(OUT / 'prompt.txt')"), ('random.Random(92)', 'random.Random(93)'), ("(H / 'prompts')", "(OUT / 'prompts')"), ("(H / 'prompts' / ", "(OUT / 'prompts' / "), ("open(H / 'runs.json', 'w')", "open(OUT / 'runs.json', 'w')")):
    assert a in src, a
    src = src.replace(a, b)
exec(compile(src, 'clean-file/setup.py', 'exec'), {'__file__': str(two / 'setup.py'), 'OUT': H})
