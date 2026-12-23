"""Does this CVE number exist? Asks MITRE's id register, which also knows ids with no public record yet.

Usage: python3 cve_exists.py CVE-2021-44228 [more ids]
Exit: 0 all published, 2 bad arguments, 3 an id is not in the register, 4 no usable answer, 5 reserved (no public record yet), 6 rejected.
With several ids the order is 4, 3, 6, 5. It says nothing about whether the CVE means what somebody told you it means. Read the record for that.
"""
import json, re, sys, urllib.error, urllib.request
args, host = sys.argv[1:], "https://cveawg.mitre.org"
if args[:1] == ["--host"]:
    host, args = args[1], args[2:]
ids = [a.upper() for a in args]
if not ids or not all(re.fullmatch(r"CVE-\d{4}-\d{4,}", i) for i in ids):
    print(__doc__, file=sys.stderr)
    sys.exit(2)
CODE = {"PUBLISHED": 0, "CVE_ID_NOT_FOUND": 3, "RESERVED": 5, "REJECTED": 6}
seen = set()
for i in ids:
    try:
        d = json.load(urllib.request.urlopen(f"{host}/api/cve-id/{i}", timeout=20))
    except urllib.error.HTTPError as e:
        try:
            d = json.loads(e.read())
        except ValueError:
            d = {}
    except Exception:
        d = {}
    said = d.get("state") or d.get("error") if isinstance(d, dict) else None
    code = CODE.get(said, 4) if isinstance(said, str) else 4
    seen.add(code)
    print(i, said if code != 4 else "NO USABLE ANSWER")
sys.exit(next((c for c in (4, 3, 6, 5) if c in seen), 0))
