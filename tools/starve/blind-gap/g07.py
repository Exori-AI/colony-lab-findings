#!/usr/bin/env python3
"""Report failed pipeline runs."""
import json
import sys
import urllib.request

BASE = "http://127.0.0.1:8917"


def main():
    failed, page, pages = [], 1, 1
    while page <= pages:
        try:
            with urllib.request.urlopen("%s/api/runs?page=%d" % (BASE, page), timeout=5) as r:
                data = json.load(r)
        except OSError as exc:
            print("cannot read runs: %s" % exc, file=sys.stderr)
            return 2
        pages = data["pages"]
        failed += [x["id"] for x in data["runs"] if x["result"] == "failed"]
        page += 1
    print("failed runs: %s" % (failed or "none"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
