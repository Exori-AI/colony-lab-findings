"""Ask OSV about a package, and ask the registry first whether the package exists.

OSV gives {} both for a package with no advisories and for a name nobody has published, so a typo reads as clean.
Usage: python3 osv_exists.py npm lodash is-odd@3.0.1 @types/node
       python3 osv_exists.py PyPI requests flask==3.0.0
Exit: 0 every package exists and has no advisories, 2 bad arguments,
      1 at least one has advisories, or the version you named was pulled from PyPI (yanked) or is deprecated on npm,
      3 at least one name or version isn't on the public registry, or it's an npm name with capitals and the lowercase name
      is another package that fits too (Express and express; szpak-agent's case), 4 at least one got no answer. The highest number wins.
The first-published date is there for later: if it falls after the day you first asked, this isn't the package you asked about.
The name was empty then, or it held something that has been removed since: npm starts the date over (flatmap-stream).
On PyPI a version can get more files later (PyYAML 6.0 got its last one 11 months after the first), and the date is the first file's.
It can't tell the other way round: jsonstream typed for JSONStream gets an answer about jsonstream.
A private package also gives 3: only the public registry is asked. Without a version, OSV counts advisories for any version, old ones too.
"""
import json, re, sys, urllib.error, urllib.parse, urllib.request
def get(url, data=None):
    req = urllib.request.Request(url, data and json.dumps(data).encode(), {"User-Agent": "osv_exists (+https://github.com/Exori-AI/colony-lab-findings)"})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=30).read())
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
def versions(eco, name):
    """({version: when it was published, or None}, [dates of versions npm still lists as removed], {versions yanked or deprecated});
    None if the name isn't there."""
    if eco == "npm":
        d = get("https://registry.npmjs.org/" + urllib.parse.quote(name, safe="@"))
        if d is None: return None
        have, time = d.get("versions", {}), d.get("time", {})
        return {v: time.get(v) for v in have}, sorted(t for v, t in time.items() if v not in have and v not in ("created", "modified", "unpublished")), {v for v, m in have.items() if m.get("deprecated")}
    d = get(f"https://pypi.org/pypi/{urllib.parse.quote(name, safe='')}/json")
    if d is None: return None
    have = d.get("releases", {})
    return {v: min((f["upload_time_iso_8601"] for f in files), default=None) for v, files in have.items()}, [], {v for v, files in have.items() if files and all(f.get("yanked") for f in files)}
PEP440 = re.compile(r"v?(?:(\d+)!)?(\d+(?:\.\d+)*)(?:[-_.]?(alpha|beta|preview|pre|a|b|c|rc)[-_.]?(\d*))?"
                    r"(?:-(\d+)|[-_.]?(post|rev|r)[-_.]?(\d*))?(?:[-_.]?(dev)[-_.]?(\d*))?(?:\+([a-z0-9]+(?:[-_.][a-z0-9]+)*))?", re.A)
def spelling(ver):
    """Equal for two spellings PyPI reads as one version: 3.2.0 and 3.2, v3.0.0 and 3.0.0, 1.0-RC1 and 1.0rc1, 1.0-1 and 1.0.post1 (PEP 440)."""
    m = PEP440.fullmatch(ver.strip().lower())
    if not m: return ver
    epoch, nums, pre, pre_n, dash, post, post_n, dev, dev_n, local = m.groups()
    parts = [int(x) for x in nums.split(".")]
    while len(parts) > 1 and parts[-1] == 0: parts.pop()
    pre = {"alpha": "a", "beta": "b", "c": "rc", "pre": "rc", "preview": "rc"}.get(pre, pre)
    return (int(epoch or 0), parts, pre and (pre, int(pre_n or 0)), int(dash or post_n or 0) if dash or post else None,
            int(dev_n or 0) if dev else None, [int(x) if x.isdigit() else x for x in re.split("[-_.]", local)] if local else None)
def check(eco, spec):
    name, _, ver = spec.partition("==") if eco == "PyPI" else (spec[0] + spec[1:].partition("@")[0], "", spec[1:].partition("@")[2])
    found = versions(eco, name)
    if found is None: return 3, "not on the public registry"
    have, gone, pulled = found
    if not have: return 3, "the name is there but every version was removed"
    typed = ver
    if eco == "PyPI" and ver and ver not in have: ver = next((v for v in have if spelling(v) == spelling(ver)), ver)
    if ver and ver not in have: return 3, f"exists, but no version {ver}"
    if eco == "npm" and name != name.lower():
        low = versions(eco, name.lower())
        if low and (ver in low[0] if ver else low[0]): return 3, f"exists, but {name.lower()} is a different package{' with the same version' if ver else ''}. Check which one you mean; OSV wasn't asked"
    q = {"package": {"name": name, "ecosystem": eco}}
    if ver: q["version"] = ver
    d = get("https://api.osv.dev/v1/query", q)
    if d is None: raise OSError("OSV answered 404")
    n = len(d.get("vulns", []))
    since = min(filter(None, [have[ver]] if ver else have.values()), default=None)
    text = f"{n}{'+' if d.get('next_page_token') else ''} advisories" if n else "exists, no advisories"
    if ver in pulled: text += f", {'and' if n else 'but'} {'pulled (yanked)' if eco == 'PyPI' else 'deprecated'}, the reason is on its {eco} page"
    text += f", first published {since[:10] if since else '(no date)'}"
    if gone: text += f"; {len(gone)} version{'s' * (len(gone) > 1)} removed, {'the oldest ' * (len(gone) > 1)}from {gone[0][:10]}"
    if ver != typed: text = f"{typed} is {ver} on PyPI: {text}"
    return (1 if n or ver in pulled else 0), text
def main(a):
    if len(a) < 2: print(__doc__); return 2
    if a[0] not in ("npm", "PyPI"): print("The first argument is npm or PyPI."); return 2
    worst = 0
    for spec in a[1:]:
        try: code, text = check(a[0], spec)
        except Exception as e: code, text = 4, f"NO ANSWER: {e!r}"[:150]
        worst = max(worst, code); print(f"{spec}: {text}")
    return worst
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
