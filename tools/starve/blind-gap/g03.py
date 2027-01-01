#!/usr/bin/env python3
"""Count failed jobs; exit 1 above the threshold."""
import sys

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE = "http://127.0.0.1:8917"
THRESHOLD = 3


def main():
    session = requests.Session()
    retry = Retry(total=3, status_forcelist=[502, 503, 504], backoff_factor=0.1)
    session.mount("http://", HTTPAdapter(max_retries=retry))
    failed, page, pages = 0, 1, 1
    try:
        while page <= pages:
            r = session.get(BASE + "/api/jobs", params={"page": page}, timeout=5)
            r.raise_for_status()
            data = r.json()
            pages = data["pages"]
            failed += sum(1 for j in data["jobs"] if j["state"] == "failed")
            page += 1
    except requests.RequestException as exc:
        print("could not read jobs: %s" % exc, file=sys.stderr)
        return 2
    print("%d failed jobs" % failed)
    return 1 if failed > THRESHOLD else 0


if __name__ == "__main__":
    sys.exit(main())
