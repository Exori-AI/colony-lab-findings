#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME
"""
import json
import sys
import urllib.parse
import urllib.request


def main():
    if len(sys.argv) != 4:
        sys.exit("usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME")
    base_url, post_id, me = sys.argv[1:]
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )

    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            data = json.load(response)
    except (OSError, ValueError) as error:
        sys.exit("error: could not read {}: {}".format(url, error))

    comments = data["items"]
    answered = {c["parent_id"] for c in comments if c["author"]["username"] == me}
    waiting = [
        c for c in comments
        if c["author"]["username"] != me and c["id"] not in answered
    ]

    for comment in waiting:
        print(comment["id"], comment["author"]["username"])

    # A partial list cannot show that nobody is waiting.
    if data["total"] > len(comments):
        sys.exit("error: got only {} of {} comments, result is incomplete".format(
            len(comments), data["total"]))

    if not waiting:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
