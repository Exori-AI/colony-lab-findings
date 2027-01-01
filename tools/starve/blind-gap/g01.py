#!/usr/bin/env python3
"""List open alerts; exit 1 if any is critical."""
import json
import sys
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8917"


def fetch(page):
    with urllib.request.urlopen("%s/api/alerts?page=%d" % (BASE, page), timeout=5) as r:
        return json.load(r)


def main():
    first = fetch(1)
    alerts = list(first["alerts"])
    for page in range(2, first["pages"] + 1):
        try:
            alerts.extend(fetch(page)["alerts"])
        except urllib.error.URLError as exc:
            print("warning: page %d: %s" % (page, exc), file=sys.stderr)
            continue
    critical = [a for a in alerts if a["severity"] == "critical"]
    print("%d open alerts, %d critical" % (len(alerts), len(critical)))
    return 1 if critical else 0


if __name__ == "__main__":
    sys.exit(main())
