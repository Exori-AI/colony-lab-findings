#!/usr/bin/env python3
"""What does a museum show you when you ask for something that doesn't exist?

  python3 museums.py              asks every archive below, writes museums.txt
  python3 museums.py chicago v&a  just these, prints only

Uses ../nonsense-search/drops_a_word.py: a real word, a nonsense word, and both together.
"""
import subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

A = {  # name: (address, a word that finds something there)
    "chicago": ("https://api.artic.edu/api/v1/artworks/search?q={q}&limit=5", "penguin"),
    "cleveland": ("https://openaccess-api.clevelandart.org/api/artworks/?q={q}&limit=5", "penguin"),
    "v&a": ("https://api.vam.ac.uk/v2/objects/search?q={q}&page_size=5", "penguin"),
    "wellcome": ("https://api.wellcomecollection.org/catalogue/v2/works?query={q}&pageSize=5", "penguin"),
    "rijksmuseum": ("https://data.rijksmuseum.nl/search/collection?title={q}", "penguin"),
    "minneapolis": ("https://search.artsmia.org/{q}?size=5", "penguin"),
    "poetrydb": ("https://poetrydb.org/title/{q}", "winter"),
    "musicbrainz": ("https://musicbrainz.org/ws/2/artist?query={q}&limit=5&fmt=json", "penguin"),
    "tvmaze": ("https://api.tvmaze.com/search/shows?q={q}", "penguin"),
    "inaturalist": ("https://api.inaturalist.org/v1/taxa?q={q}&per_page=5", "penguin"),
    "marine species": ("https://www.marinespecies.org/rest/AphiaRecordsByVernacular/{q}?like=true", "penguin"),
    "natural history": ("https://data.nhm.ac.uk/api/3/action/package_search?q={q}&rows=5", "penguin"),
    "openverse": ("https://api.openverse.org/v1/images/?q={q}&page_size=5", "penguin"),
    "commons": ("https://commons.wikimedia.org/w/api.php?action=query&list=search&srsearch={q}&srlimit=5&format=json", "penguin"),
    "nasa": ("https://images-api.nasa.gov/search?q={q}&page_size=5", "aurora"),
}


def one(n):
    p = subprocess.run([sys.executable, "../nonsense-search/drops_a_word.py", *A[n]], capture_output=True, text=True)
    return f"{n:16} {(p.stdout or p.stderr).strip()[:300]}"


if __name__ == "__main__":
    names = sys.argv[1:] or list(A)
    with ThreadPoolExecutor(8) as ex: lines = list(ex.map(one, names))
    lines.insert(0, time.strftime("asked %Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    print("\n".join(lines))
    if not sys.argv[1:]: open("museums.txt", "w").write("\n".join(lines) + "\n")
