#!/usr/bin/env python3
"""Check certificate expiry for every known host."""
import json
import sys
import urllib.request

BASE = "http://127.0.0.1:8917"
MIN_DAYS = 14


def get(path):
    with urllib.request.urlopen(BASE + path, timeout=5) as r:
        return json.load(r)


def main():
    code = 0
    for host in get("/api/certs")["hosts"]:
        try:
            days = get("/api/certs/" + host)["days_left"]
            code = 1 if days < MIN_DAYS else 0
            print("%s: %d days" % (host, days))
        except OSError as exc:
            code = 2
            print("%s: check failed (%s)" % (host, exc))
    return code


if __name__ == "__main__":
    sys.exit(main())
