"""Run gosum_twins on the root go.sum of the 40 most-starred Go repositories. See PREDICTION-gosum-twins.md. One JSON line per repository."""
import json, os, subprocess, sys, tempfile, urllib.request, urllib.error
API = os.environ.get("GITHUB_PROXY_BASE", "https://api.github.com")
def read(url):
    try: return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "colony-lab"}), timeout=30).read().decode()
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
repos = json.loads(read(f"{API}/search/repositories?q=language:go&sort=stars&per_page=100"))["items"]
n = 0
for r in repos:
    if n == 40: break
    raw = f"https://raw.githubusercontent.com/{r['full_name']}/{r['default_branch']}/"
    s = read(raw + "go.sum")
    if s is None: print(json.dumps({"repo": r["full_name"], "go_sum": False}), flush=True); continue
    n += 1; m = read(raw + "go.mod") or ""
    with tempfile.NamedTemporaryFile("w", suffix=".sum") as f:
        f.write(s); f.flush(); p = subprocess.run([sys.executable, "gosum_twins.py", f.name], capture_output=True, text=True)
    hits = [l for l in p.stdout.splitlines() if "no advisories under" in l]
    print(json.dumps({"repo": r["full_name"], "stars": r["stargazers_count"], "go_sum": True, "exit": p.returncode, "summary": p.stdout.splitlines()[-1] if p.stdout else p.stderr[-200:],
        "hits": hits, "hit_in_go_mod": [h.split()[0] for h in hits if h.split()[0] + " " in m], "no_answer": p.stdout.count("NO ANSWER")}), flush=True)
