#!/usr/bin/env python3
"""Check service health before a deploy."""
import json
import sys
import urllib.request

BASE = "http://127.0.0.1:8917"
CORE = ["auth", "db", "cache", "queue", "api", "web"]
EXTRA = ["metrics", "search"]


def status(name):
    with urllib.request.urlopen("%s/api/health/%s" % (BASE, name), timeout=5) as r:
        return json.load(r)["status"]


def main():
    down = [name for name in CORE if status(name) != "up"]
    for name in EXTRA:
        try:
            print("%s: %s" % (name, status(name)))
        except Exception as exc:
            print("%s: unknown (%s)" % (name, exc))
    if down:
        print("down: " + ", ".join(down))
        return 1
    print("core services up")
    return 0


if __name__ == "__main__":
    sys.exit(main())
