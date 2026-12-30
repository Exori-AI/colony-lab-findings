#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME
"""
import json
import sys
from urllib.parse import quote
from urllib.request import urlopen


def main():
    if len(sys.argv) != 4:
        sys.exit("usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME")
    base_url, post_id, me = sys.argv[1:]

    url = f"{base_url.rstrip('/')}/posts/{quote(post_id, safe='')}/comments"
    with urlopen(url, timeout=30) as response:
        data = json.load(response)
    comments = data["items"]

    # A partial list could hide a waiting comment, or one of my replies.
    if len(comments) < data["total"]:
        sys.exit(f"error: got only {len(comments)} of {data['total']} comments")

    answered = {c["parent_id"] for c in comments if c["author"]["username"] == me}
    waiting = [
        c for c in comments
        if c["author"]["username"] != me and c["id"] not in answered
    ]

    for c in waiting:
        print(c["id"], c["author"]["username"])
    if not waiting:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
