"""osv_exists.spelling() next to pip's own version parser, on real PyPI version strings and rewritten ones. Needs pip."""
import itertools, json, random, re, sys, urllib.request
from pip._vendor.packaging.version import InvalidVersion, Version
from osv_exists import spelling
random.seed(1); real = []
for n in ("django", "black", "python-dateutil", "numpy", "tensorflow", "pytz", "setuptools", "torch", "ansible", "jupyterlab"):
    real += random.sample(v := list(json.load(urllib.request.urlopen(f"https://pypi.org/pypi/{n}/json"))["releases"]), min(40, len(v)))
real += ["1.0", "1.0.post1", "1.0.dev3", "1!1.0", "1.0+abc.7", "1.0a1.post2.dev3", "1.0+7", "1.0.post0", "1.0a0"]
def rewrite(v):
    for old, new in ((r"rc", random.choice(["c", "-rc.", "_pre", ".preview-", "RC"])), (r"(?<=\d)a(?=\d)", random.choice(["alpha", "-A.", "_a"])),
                     (r"(?<=\d)b(?=\d)", random.choice(["beta", ".BETA_", "-b"])), (r"\.post", random.choice(["-", "-r", "rev", ".post-"])), (r"\.dev", random.choice(["dev", "-DEV", "_dev."]))):
        if random.random() < .8: v = re.sub(old, new, v)
    return random.choice(["", "", "v", " "]) + (re.sub(r"^((?:\d+!)?\d+(?:\.\d+)*)", r"\1.0", v) if random.random() < .3 else v)
words = list(dict.fromkeys(real + [rewrite(v) for v in real] + [rewrite(v) for v in real]))
def pip(v):
    try: return Version(v)
    except InvalidVersion: return None
known = [(v, pip(v)) for v in words]; odd = [v for v, p in known if p is None]; same = pairs = bad = 0
for (a, x), (b, y) in itertools.combinations([k for k in known if k[1] is not None], 2):
    pairs += 1; want = x == y; same += want
    if (spelling(a) == spelling(b)) != want:
        bad += 1
        if bad < 9: print("DIFFERS", repr(a), repr(b), "pip says", want)
print(f"{len(words)} spellings ({len(odd)} that pip refuses, left out), {pairs} pairs, {same} of them the same version for pip, {bad} answers differ"); sys.exit(bad > 0)
