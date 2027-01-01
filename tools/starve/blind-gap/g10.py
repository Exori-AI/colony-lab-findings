#!/usr/bin/env python3
"""Audit storage buckets for public access."""
import sys

import requests

BASE = "http://127.0.0.1:8917"


def main():
    session = requests.Session()
    r = session.get(BASE + "/api/buckets", timeout=5)
    r.raise_for_status()
    public = []
    for name in r.json()["buckets"]:
        info = session.get("%s/api/buckets/%s" % (BASE, name), timeout=5).json()
        if info.get("public"):
            public.append(name)
    print("public buckets: %s" % (", ".join(public) or "none"))
    return 1 if public else 0


if __name__ == "__main__":
    sys.exit(main())
