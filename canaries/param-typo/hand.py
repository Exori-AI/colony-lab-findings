"""The answers the checker couldn't settle, laid side by side: what each question returned, as a short list a person can compare."""
import json
from concurrent.futures import ThreadPoolExecutor
from survey import APIS
from param_typo import plan, ask
PICK = {
    "GitLab projects": lambda d: [x["path_with_namespace"][:40] for x in d],
    "npm search": lambda d: [len(d["objects"]), d["total"], [x["package"]["name"] for x in d["objects"]][:6]],
    "Wikipedia": lambda d: [len(d["query"]["search"]), [x["title"] for x in d["query"]["search"]][:5], d.get("warnings")],
    "DataCite": lambda d: [d["meta"]["total"], [x["id"] for x in d["data"]]],
    "REST Countries": lambda d: [len(d), sorted(d[0])[:8] if isinstance(d, list) else str(d)[:200]],
    "GBIF species": lambda d: [d["count"], [(x.get("scientificName"), x.get("rank")) for x in d["results"]]],
}
def one(a):
    name, u, p, _ = a; pl = plan(u, p); rows = []
    for label, url in zip(("right", "typo", "left out", "right again"), pl[2:] + (pl[2],)):
        s, t, _h = ask(url)
        try: rows.append(f"  {label:12}{s} {PICK[name](json.loads(t))}")
        except Exception as e: rows.append(f"  {label:12}{s} {e!r} {t[:200]}")
    return name + "\n" + "\n".join(rows)
import sys
from concurrent.futures import as_completed
ex = ThreadPoolExecutor(6)
for f in as_completed([ex.submit(one, a) for a in APIS if a[0] in PICK]): print(f.result(), flush=True)
