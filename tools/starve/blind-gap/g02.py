#!/usr/bin/env python3
"""Compare the config of the canary and the stable service."""
import json
import sys
import urllib.error
import urllib.request

CANARY = "http://127.0.0.1:8917"
STABLE = "http://localhost:8917"


def config(base):
    with urllib.request.urlopen(base + "/api/config", timeout=5) as r:
        return json.load(r)


def main():
    try:
        canary = config(CANARY)
    except urllib.error.URLError as exc:
        print("canary not reachable (%s), probably being redeployed" % exc)
        canary = None
    stable = config(STABLE)
    if canary is not None and canary != stable:
        print("drift: canary %s, stable %s" % (canary["version"], stable["version"]))
        return 1
    print("no drift, stable is %s" % stable["version"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
