"""Are deadweight's labels right?  python3 static/labels.py <deadweight clone, v0.42.0> <claude binary> [how many, 24, or quote]

Takes spellings at random (seed 170) from their list and runs each once, with a local server in the model's place. Exit 0 if all agree.
`quote` takes every spelling with a code fence in a > quote instead.
"""
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(Path(sys.argv[1]) / 'tests')]
import test_import_markup as theirs  # noqa: E402
import try_cases as c  # noqa: E402

what = sys.argv[3] if len(sys.argv) > 3 else '24'
if what == 'quote':
    some = [f for f in theirs.FORMS if re.search(r'^> *(```|~~~)', f[0], re.M)]
else:
    some = random.Random(170).sample(theirs.FORMS, int(what))
same = 0
for form, label in some:
    text = '# shop-api\n\n' + form.replace('P', '@docs/shop-x.md') + '\n'
    sent, _ = c.go(sys.argv[2], {'CLAUDE.md': text.encode(), 'docs/shop-x.md': c.F})
    loaded = c.FACT in sent
    same += loaded == label
    print(f"{'same' if loaded == label else 'OTHER':6}{'loads' if loaded else 'does not':10}{form!r}", flush=True)
print(f'{same} of {len(some)} the same')
sys.exit(same != len(some))
