"""Ask vulnerability sources about a package or CVE that doesn't exist. Which ones say so?

One keyless request per row. Usage: python3 missing_vuln.py OUT.jsonl
Each made-up thing has a real twin as control. GUESS was written and pushed before the first run.
Exit 3: a row got no HTTP answer, or a refusal (401, 403, 429, 5xx), or a real twin came back empty. Then its row means nothing.
"""
import datetime, json, sys, urllib.error, urllib.request
P, C, REAL_C = "exori-does-not-exist-zz1", "CVE-2019-99999", "CVE-2021-44228"
GH, RH = "https://api.github.com/advisories?per_page=3&", "https://access.redhat.com/hydra/rest/securitydata/"
BULK = "https://registry.npmjs.org/-/npm/v1/security/advisories/bulk"
# name, url for x, made-up x, real x with findings, POST body for x, GUESS: does it say "missing"?, my probability
ROWS = [
    ("NVD, CVE id", "https://services.nvd.nist.gov/rest/json/cves/2.0?cveId={}", C, REAL_C, None, False, .75),
    ("MITRE CVE services, CVE id", "https://cveawg.mitre.org/api/cve/{}", C, REAL_C, None, True, .95),
    ("EPSS, CVE id", "https://api.first.org/data/v1/epss?cve={}", C, REAL_C, None, False, .95),
    ("CIRCL, CVE id", "https://cve.circl.lu/api/cve/{}", C, REAL_C, None, True, .6),
    ("Red Hat, CVE id", RH + "cve/{}.json", C, REAL_C, None, True, .9),
    ("GitHub advisories, CVE id", GH + "cve_id={}", C, REAL_C, None, False, .95),
    ("GitHub advisories, npm package", GH + "ecosystem=npm&affects={}", P, "lodash", None, False, .95),
    ("Red Hat, package", RH + "cve.json?per_page=3&package={}", P, "openssl", None, False, .85),
    ("npm audit, package", BULK, P, "lodash", '{{"{}":["4.17.0"]}}', False, .95),
    ("deps.dev, npm package", "https://api.deps.dev/v3/systems/npm/packages/{}", P, "lodash", None, True, .95),
    ("ecosyste.ms advisories, npm package", "https://advisories.ecosyste.ms/api/v1/advisories?ecosystem=npm&per_page=3&package_name={}", P, "lodash", None, False, .9),
]
def ask(url, data):
    head = {"User-Agent": "colony-lab-findings missing (+https://github.com/Exori-AI/colony-lab-findings)", "Accept": "application/json", "Content-Type": "application/json"}
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, data and data.encode(), head), timeout=30)
    except urllib.error.HTTPError as e:
        r = e
    except Exception as e:
        return None, repr(e)
    return r.getcode(), " ".join(r.read().decode(errors="replace").split())
bad = 0
with open(sys.argv[1], "x") as out:
    for name, url, fake, real, body, guess, p in ROWS:
        (code, text), (rcode, rtext) = (ask(url.format(x), body and body.format(x)) for x in (fake, real))
        usable = code is not None and code not in (401, 403, 429) and code < 500 and rcode == 200 and len(rtext) > len(text)
        says = 400 <= code < 500 if usable else None
        bad += not usable
        row = {"at": datetime.datetime.now(datetime.timezone.utc).strftime("%FT%TZ"), "what": name, "asked": fake, "status": code, "says_missing": says, "guess": guess, "p": p,
               "body": text[:300], "control": real, "control_status": rcode, "control_length": len(rtext), "control_body": rtext[:200]}
        out.write(json.dumps(row) + "\n")
        print(code, "says missing" if says else "NOT USABLE" if says is None else "doesn't say", name, "|", text[:80], "| control", rcode, len(rtext), "" if says is None or says == guess else "| GUESS WRONG")
sys.exit(3 if bad else 0)
