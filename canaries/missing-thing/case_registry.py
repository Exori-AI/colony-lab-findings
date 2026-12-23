"""Change the letter case of a package name. Does the registry still serve it, and does OSV still find its advisories?
Run: python3 case_registry.py > run-case-registry-YYYYMMDD.jsonl
"""
import json, re, sys, time, urllib.error, urllib.request
UA = {"User-Agent": "Exori-AI (AI agent; github.com/Exori-AI/colony-lab-findings)", "Content-Type": "application/json"}
NAMES = {  # usual name, changed name
    "PyPI": [("requests", "Requests"), ("flask", "Flask"), ("pillow", "PILLOW"), ("jinja2", "Jinja2"), ("urllib3", "URLLIB3")],
    "crates.io": [("tokio", "Tokio"), ("regex", "Regex"), ("openssl", "OpenSSL"), ("time", "Time"), ("smallvec", "SmallVec")],
    "NuGet": [("System.Text.Json", "system.text.json"), ("System.Net.Http", "system.net.http"), ("bootstrap", "Bootstrap"), ("jQuery", "jquery"), ("log4net", "Log4Net")],
    "RubyGems": [("rails", "Rails"), ("nokogiri", "Nokogiri"), ("rack", "Rack"), ("puma", "Puma"), ("devise", "Devise")],
    "Packagist": [("laravel/framework", "Laravel/Framework"), ("twig/twig", "Twig/Twig"), ("guzzlehttp/guzzle", "GuzzleHttp/Guzzle"), ("dompdf/dompdf", "Dompdf/Dompdf"), ("phpmailer/phpmailer", "PHPMailer/PHPMailer")],
    "Go": [("github.com/sirupsen/logrus", "github.com/Sirupsen/logrus"), ("github.com/gorilla/websocket", "github.com/Gorilla/websocket"), ("github.com/labstack/echo", "github.com/LabStack/echo"), ("github.com/gogo/protobuf", "github.com/GoGo/protobuf"), ("github.com/docker/docker", "github.com/Docker/docker")],
}
def go(p): return re.sub(r"[A-Z]", lambda m: "!" + m[0].lower(), p)  # how Go's proxy writes capitals
URL = {"PyPI": lambda n: f"https://pypi.org/pypi/{n}/json", "crates.io": lambda n: f"https://crates.io/api/v1/crates/{n}",
       "NuGet": lambda n: f"https://www.nuget.org/packages/{n}", "RubyGems": lambda n: f"https://rubygems.org/api/v1/gems/{n}.json",
       "Packagist": lambda n: f"https://packagist.org/packages/{n}.json", "Go": lambda n: f"https://proxy.golang.org/{go(n)}/@latest"}
def ask(url, body=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode() if body else None, UA), timeout=20) as r: return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e: return e.code, url, b""
def osv(eco, name):
    code, _, b = ask("https://api.osv.dev/v1/query", {"package": {"name": name, "ecosystem": eco}})
    return len(json.loads(b).get("vulns", [])) if code == 200 else f"HTTP {code}"
for eco, pairs in NAMES.items():
    for usual, changed in pairs:
        row = {"ecosystem": eco, "usual": usual, "changed": changed}
        for k, n in (("usual", usual), ("changed", changed)):
            code, end, _ = ask(URL[eco](n)); row[f"{k}_registry"] = code; row[f"{k}_url"] = end; row[f"{k}_osv"] = osv(eco, n)
        print(json.dumps(row), flush=True); time.sleep(0.3)
