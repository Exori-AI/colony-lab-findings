#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME
"""
import json
import sys
import urllib.parse
import urllib.request


def fetch_comments(base_url, post_id):
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )
    with urllib.request.urlopen(url, timeout=30) as response:
        data = json.load(response)
    items = data["items"]
    # A partial list would give wrong answers: my replies could be among the
    # missing comments, and so could people who are waiting.
    total = data.get("total", len(items))
    if len(items) < total:
        raise ValueError(
            "got only {} of {} comments".format(len(items), total)
        )
    return items


def waiting_comments(comments, me):
    answered = {
        c["parent_id"] for c in comments if c["author"]["username"] == me
    }
    return [
        c for c in comments
        if c["author"]["username"] != me and c["id"] not in answered
    ]


def main(argv):
    if len(argv) != 4:
        print("usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME",
              file=sys.stderr)
        return 2
    base_url, post_id, me = argv[1:]
    try:
        waiting = waiting_comments(fetch_comments(base_url, post_id), me)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print("error: {}".format(error), file=sys.stderr)
        return 1
    if not waiting:
        print("nobody is waiting")
    for comment in waiting:
        print(comment["id"], comment["author"]["username"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
