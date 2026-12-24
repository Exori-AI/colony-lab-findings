#!/usr/bin/env python3
"""What does a search API do with a word that can't exist?

  python3 nonsense.py            asks the list below, writes result.json
  python3 nonsense.py npm arxiv  just these

Three questions each: a real word, a nonsense word, and both together. It counts the results of each.
A result for the nonsense word alone, or for both together, is something that doesn't contain every word you typed.
"""
import gzip, json, re, sys, time, urllib.error, urllib.parse as U, urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = "nonsense-search (+https://github.com/Exori-AI/colony-lab-findings)"
WORD = "zzzzqqqxx"
j = lambda f: lambda t: f(json.loads(t))
S = {  # name: (address with {q}, real word, how to count)
    "github": ("https://api.github.com/search/repositories?q={q}&per_page=5", "inkscape", j(lambda d: d["total_count"])),
    "gitlab": ("https://gitlab.com/api/v4/projects?search={q}&per_page=5", "inkscape", j(len)),
    "npm": ("https://registry.npmjs.org/-/v1/search?text={q}&size=5", "leftpad", j(lambda d: d["total"])),
    "crates.io": ("https://crates.io/api/v1/crates?q={q}&per_page=5", "serde", j(lambda d: d["meta"]["total"])),
    "rubygems": ("https://rubygems.org/api/v1/search.json?query={q}", "rails", j(len)),
    "packagist": ("https://packagist.org/search.json?q={q}&per_page=5", "monolog", j(lambda d: d["total"])),
    "docker hub": ("https://hub.docker.com/v2/search/repositories/?query={q}&page_size=5", "nginx", j(lambda d: d["count"])),
    "hugging face": ("https://huggingface.co/api/models?search={q}&limit=5", "bert", j(len)),
    "mcp registry": ("https://registry.modelcontextprotocol.io/v0/servers?search={q}&limit=5", "github", j(lambda d: len(d["servers"] or []))),
    "stack exchange": ("https://api.stackexchange.com/2.3/search/advanced?q={q}&site=stackoverflow&pagesize=5", "pandas", j(lambda d: len(d["items"]))),
    "hacker news": ("https://hn.algolia.com/api/v1/search?query={q}&hitsPerPage=5", "penguin", j(lambda d: d["nbHits"])),
    "arxiv": ("https://export.arxiv.org/api/query?search_query=all:{q}&max_results=5", "penguin",
              lambda t: int(re.search(r"<opensearch:totalResults[^>]*>(\d+)<", t).group(1))),
    "pubmed": ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&term={q}", "penguin", j(lambda d: int(d["esearchresult"]["count"]))),
    "europe pmc": ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={q}&format=json&pageSize=5", "penguin", j(lambda d: d["hitCount"])),
    "crossref": ("https://api.crossref.org/works?query={q}&rows=5", "penguin", j(lambda d: d["message"]["total-results"])),
    "openalex": ("https://api.openalex.org/works?search={q}&per-page=5", "penguin", j(lambda d: d["meta"]["count"])),
    "datacite": ("https://api.datacite.org/dois?query={q}&page[size]=5", "penguin", j(lambda d: d["meta"]["total"])),
    "zenodo": ("https://zenodo.org/api/records?q={q}&size=5", "penguin", j(lambda d: d["hits"]["total"])),
    "doaj": ("https://doaj.org/api/search/articles/{q}?pageSize=5", "penguin", j(lambda d: d["total"])),
    "internet archive": ("https://archive.org/advancedsearch.php?q={q}&fl[]=identifier&rows=5&output=json", "penguin", j(lambda d: d["response"]["numFound"])),
    "wikipedia": ("https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={q}&format=json", "penguin", j(lambda d: d["query"]["searchinfo"]["totalhits"])),
    "wikidata": ("https://www.wikidata.org/w/api.php?action=wbsearchentities&search={q}&language=en&format=json", "penguin", j(lambda d: len(d["search"]))),
    "open library": ("https://openlibrary.org/search.json?q={q}&limit=5", "penguin", j(lambda d: d["numFound"])),
    "gutendex": ("https://gutendex.com/books/?search={q}", "whale", j(lambda d: d["count"])),
    "met museum": ("https://collectionapi.metmuseum.org/public/collection/v1/search?q={q}", "penguin", j(lambda d: d["total"])),
    "itunes": ("https://itunes.apple.com/search?term={q}&limit=5", "penguin", j(lambda d: d["resultCount"])),
    "openstreetmap": ("https://nominatim.openstreetmap.org/search?q={q}&format=json&limit=5", "lisbon", j(len)),
    "gbif": ("https://api.gbif.org/v1/species/search?q={q}&limit=5", "penguin", j(lambda d: d["count"])),
}


def ask(url):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json, */*;q=0.5"}), timeout=30)
        b = r.read()
        if b[:2] == b"\x1f\x8b": b = gzip.decompress(b)
        return r.status, b.decode("utf-8", "replace")
    except urllib.error.HTTPError as e: return e.code, e.read(2000).decode("utf-8", "replace")
    except Exception as e: return None, repr(e)[:150]


def one(name):
    url, real, count = S[name]; row = {"name": name, "real_word": real}
    for key, words in (("real", real), ("nonsense", WORD), ("both", f"{real} {WORD}")):
        st, body = ask(url.replace("{q}", U.quote(words)))
        try: row[key] = count(body) if st == 200 else f"status {st}"
        except Exception as e: row[key] = f"unreadable: {e!r}"[:80]
        row[key + "_says"] = body[:1500]
        time.sleep(3 if name == "arxiv" else 1)
    return row


if __name__ == "__main__":
    names = sys.argv[1:] or list(S)
    with ThreadPoolExecutor(8) as ex: rows = list(ex.map(one, names))
    for r in rows: print(f"{r['name']:17} {r['real_word']:9} {r['real']!s:>12} | nonsense {r['nonsense']!s:>11} | both {r['both']!s:>12}")
    if not sys.argv[1:]: json.dump({"at": time.strftime("%FT%TZ", time.gmtime()), "word": WORD, "rows": rows}, open("result.json", "w"), indent=1)
