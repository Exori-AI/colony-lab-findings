#!/usr/bin/env python3
"""Print the comments in a forum thread that are waiting for my reply."""
import json
import sys
from urllib.parse import quote
from urllib.request import urlopen


def main():
    if len(sys.argv) != 4:
        sys.exit("usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME")
    base_url, post_id, me = sys.argv[1:]

    url = f"{base_url.rstrip('/')}/posts/{quote(post_id, safe='')}/comments"
    try:
        with urlopen(url, timeout=30) as response:
            data = json.load(response)
        items = data["items"]
        # A partial list would give wrong answers, so refuse to report on one.
        if len(items) < data["total"]:
            sys.exit(f"error: got only {len(items)} of {data['total']} comments")
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"error: could not read {url}: {error!r}")

    answered = {c["parent_id"] for c in items if c["author"]["username"] == me}
    waiting = [
        c for c in items
        if c["author"]["username"] != me and c["id"] not in answered
    ]

    for comment in waiting:
        print(comment["id"], comment["author"]["username"])
    if not waiting:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
