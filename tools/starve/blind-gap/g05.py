#!/usr/bin/env python3
"""Show which remote items are missing from the local list."""
import sys

import requests

BASE = "http://127.0.0.1:8917"
LOCAL = {"item-0", "item-1", "item-2", "item-4"}


def remote_items():
    items, cursor = [], 0
    while cursor is not None:
        data = requests.get(BASE + "/api/items", params={"cursor": cursor}, timeout=5).json()
        items.extend(data.get("items", []))
        cursor = data.get("next")
    return items


def main():
    try:
        remote = remote_items()
    except (requests.ConnectionError, requests.Timeout) as exc:
        print("sync failed: %s" % exc, file=sys.stderr)
        return 1
    new = [i for i in remote if i not in LOCAL]
    print("%d items to add" % len(new))
    for item in new:
        print("  + " + item)
    return 0


if __name__ == "__main__":
    sys.exit(main())
