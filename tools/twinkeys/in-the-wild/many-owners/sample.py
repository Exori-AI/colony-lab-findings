"""sample.py CORPUS OUT: one file per different text in the corpus (linked into OUT/distinct), and the current original of 1,500 of them,
fetched from GitHub into OUT/originals. Seed 20270101. Prints counts only."""
import concurrent.futures as cf, hashlib, os, random, sys, urllib.request

corpus, out = sys.argv[1:3]
url = dict(line.split(None, 1) for line in open(f"{corpus}/repos_fullpath.csv", encoding="utf-8") if " " in line.strip())
first = {}
names = sorted(os.listdir(f"{corpus}/json_schema_corpus"), key=lambda n: (len(n), n))
for n in names:
    with open(f"{corpus}/json_schema_corpus/{n}", "rb") as f:
        first.setdefault(hashlib.sha256(f.read()).digest(), n)
for d in ("distinct", "originals"):
    os.makedirs(f"{out}/{d}", exist_ok=True)
for n in first.values():
    if not os.path.exists(f"{out}/distinct/{n}"):
        os.link(f"{corpus}/json_schema_corpus/{n}", f"{out}/distinct/{n}")
# the corpus calls its copy of js_7.json pp_7.json
url = {n.replace("js_", "pp_", 1): u for n, u in url.items()}
pool = sorted(n for n in first.values() if n in url)
pick = random.Random(20270101).sample(pool, 1500)


def get(n):
    try:
        with urllib.request.urlopen(url[n].strip().replace("http://", "https://", 1), timeout=20) as r:
            body = r.read()
        with open(f"{out}/originals/{n}", "wb") as f:
            f.write(body)
        return "fetched"
    except Exception as e:
        return str(getattr(e, "code", type(e).__name__))


with cf.ThreadPoolExecutor(8) as ex:
    got = list(ex.map(get, pick))
print(f"{len(names)} files, {len(first)} different texts, {len(pool)} of those with an address")
print({k: got.count(k) for k in sorted(set(got))})
