"""Ask 30 public web APIs, no key needed, one misspelled parameter each. The guess for each one was written before any was asked."""
import json, datetime, sys
from concurrent.futures import ThreadPoolExecutor
from param_typo import plan, ask, judge
N, R, W, I = "NAMES IT", "REFUSES", "WARNS", "IGNORES IT"
APIS = [  # name, address, parameter to misspell, my guess
    ("GitHub issues", "https://api.github.com/repos/expressjs/express/issues?state=closed&per_page=5", "state", I),
    ("GitLab projects", "https://gitlab.com/api/v4/projects?search=inkscape&per_page=5", "search", I),
    ("npm search", "https://registry.npmjs.org/-/v1/search?text=lodash&size=5", "size", I),
    ("crates.io", "https://crates.io/api/v1/crates?q=serde&per_page=5", "q", I),
    ("RubyGems search", "https://rubygems.org/api/v1/search.json?query=rails&page=2", "page", I),
    ("Packagist search", "https://packagist.org/search.json?q=monolog&type=symfony-bundle", "type", I),
    ("Docker Hub tags", "https://hub.docker.com/v2/repositories/library/alpine/tags?page_size=5&name=edge", "name", I),
    ("Hugging Face models", "https://huggingface.co/api/models?search=whisper&limit=5", "search", I),
    ("Stack Exchange", "https://api.stackexchange.com/2.3/questions?site=stackoverflow&tagged=haskell&pagesize=5", "tagged", I),
    ("Hacker News search", "https://hn.algolia.com/api/v1/search?query=sqlite&tags=story&hitsPerPage=5", "tags", I),
    ("Wikipedia", "https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch=penguin&srlimit=3&format=json", "srlimit", W),
    ("Wikidata", "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=penguin&language=en&type=property&format=json", "type", W),
    ("OpenAlex", "https://api.openalex.org/works?search=penguin&per-page=3&filter=publication_year:2020", "filter", N),
    ("Crossref", "https://api.crossref.org/works?query=penguin&rows=3&filter=from-pub-date:2020", "filter", N),
    ("DataCite", "https://api.datacite.org/dois?query=penguin&page[size]=3", "query", I),
    ("Zenodo", "https://zenodo.org/api/records?q=penguin&size=3", "q", I),
    ("Europe PMC", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=penguin&format=json&pageSize=3", "pageSize", I),
    ("PubMed", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=penguin&retmode=json&retmax=5", "retmax", I),
    ("arXiv", "https://export.arxiv.org/api/query?search_query=all:penguin&max_results=3", "max_results", I),
    ("Open Library", "https://openlibrary.org/search.json?q=penguin&limit=3&language=fre", "language", I),
    ("Project Gutenberg (Gutendex)", "https://gutendex.com/books?search=austen&languages=fr", "languages", I),
    ("Met Museum", "https://collectionapi.metmuseum.org/public/collection/v1/search?q=penguin&hasImages=true", "hasImages", I),
    ("iTunes search", "https://itunes.apple.com/search?term=penguin&entity=podcast&limit=5", "entity", I),
    ("OpenStreetMap search", "https://nominatim.openstreetmap.org/search?q=springfield&format=json&limit=5&countrycodes=au", "countrycodes", I),
    ("Open-Meteo", "https://api.open-meteo.com/v1/forecast?latitude=52.5&longitude=13.4&daily=sunrise&timezone=UTC&forecast_days=2", "forecast_days", I),
    ("Exchange rates (Frankfurter)", "https://api.frankfurter.dev/v1/2026-12-01?base=USD&symbols=EUR", "symbols", I),
    ("World Bank", "https://api.worldbank.org/v2/country/BRA/indicator/SP.POP.TOTL?format=json&date=2020&per_page=5", "date", I),
    ("REST Countries", "https://restcountries.com/v3.1/region/oceania?fields=name", "fields", I),
    ("Datamuse", "https://api.datamuse.com/words?ml=snow&max=5", "max", I),
    ("GBIF species", "https://api.gbif.org/v1/species/search?q=penguin&limit=3&rank=GENUS", "rank", I),
]
if __name__ == "__main__":
    plans = [plan(u, p) for _, u, p, _ in APIS]; answers = [[] for _ in APIS]
    for turn in range(5):                               # one question per API per round, all APIs side by side
        with ThreadPoolExecutor(30) as ex: got = list(ex.map(lambda pl: ask((pl[2:] + (pl[4], pl[2]))[turn]), plans))
        for k, g in enumerate(got): answers[k].append(g)
        print("round", turn + 1, datetime.datetime.now(datetime.timezone.utc).strftime("%FT%TZ"), file=sys.stderr)
    out = []
    for (name, u, p, guess), pl, an in zip(APIS, plans, answers):
        v, code, why = judge(p, pl[0], pl[1], *an)
        out.append(dict(api=name, address=u, param=p, typo=pl[0], guess=guess, verdict=v, why=why))
        print(f"{'hit ' if v == guess else 'MISS' if code != 2 else 'n/a '} {name:30}{v:15} guess {guess:11} {why[:230]}")
    json.dump(out, open(sys.argv[1], "w"), indent=1)
