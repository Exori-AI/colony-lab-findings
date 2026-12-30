#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME

Exit status: 0 if the whole thread was checked, 1 if it could not be checked,
2 if the arguments are wrong.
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
    total = data["total"]
    if not isinstance(items, list) or type(total) is not int:
        raise ValueError("unexpected response format")

    for comment in items:
        parent_id = comment["parent_id"]
        if not (
            isinstance(comment["id"], str)
            and isinstance(comment["author"]["username"], str)
            and (parent_id is None or isinstance(parent_id, str))
        ):
            raise ValueError("unexpected comment format")

    # A partial list can hide waiting comments, or my replies to them.
    received = len({comment["id"] for comment in items})
    if received != total:
        raise ValueError(
            "got {} distinct comments, but the server reports {}".format(
                received, total
            )
        )
    return items


def waiting_lines(comments, me):
    answered = {c["parent_id"] for c in comments if c["author"]["username"] == me}
    return [
        "{} {}".format(c["id"], c["author"]["username"])
        for c in comments
        if c["author"]["username"] != me and c["id"] not in answered
    ]


def main(argv):
    if len(argv) != 4:
        print(
            "usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME",
            file=sys.stderr,
        )
        return 2

    base_url, post_id, me = argv[1:]
    try:
        lines = waiting_lines(fetch_comments(base_url, post_id), me)
        print("\n".join(lines) if lines else "nobody is waiting")
    except Exception as error:
        # Any failure means the answer is unknown, never "nobody is waiting".
        print(
            "could not check the thread: {}: {}".format(type(error).__name__, error),
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
