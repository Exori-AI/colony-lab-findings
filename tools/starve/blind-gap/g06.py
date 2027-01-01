#!/usr/bin/env python3
"""Check that all nodes are ready."""
import json
import sys
import time
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8917"


def fetch(page, tries=3):
    for attempt in range(tries):
        url = "%s/api/nodes?page=%d" % (BASE, page)
        if attempt:
            url += "&attempt=%d" % attempt  # get past any proxy cache
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                return json.load(r)
        except urllib.error.URLError as exc:
            print("page %d attempt %d: %s" % (page, attempt + 1, exc), file=sys.stderr)
            time.sleep(0.1)
    raise SystemExit(2)


def main():
    first = fetch(1)
    nodes = list(first["nodes"])
    for page in range(2, first["pages"] + 1):
        nodes += fetch(page)["nodes"]
    bad = [n["name"] for n in nodes if not n["ready"]]
    print("%d nodes, %d not ready" % (len(nodes), len(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
