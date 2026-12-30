#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME

Exit status is 0 if the thread was checked, and 2 if it could not be checked.
In the second case the reason goes to stderr and nothing is printed to stdout.
"""

import json
import sys
import urllib.parse
import urllib.request

TIMEOUT_SECONDS = 30


def fetch_comments(base_url, post_id):
    """Return every comment of the post, or raise if that is not possible."""
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )
    with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
        data = json.load(response)

    if not isinstance(data, dict):
        raise ValueError("the response is not a JSON object")
    items, total = data.get("items"), data.get("total")
    if not isinstance(items, list) or type(total) is not int:
        raise ValueError("the response lacks an 'items' list or a 'total' count")

    for item in items:
        if not (
            isinstance(item, dict)
            and isinstance(item.get("id"), str)
            and "parent_id" in item
            and isinstance(item["parent_id"], (str, type(None)))
            and isinstance(item.get("author"), dict)
            and isinstance(item["author"].get("username"), str)
        ):
            raise ValueError("unexpected comment format: {!r}".format(item))

    # A partial list could hide waiting comments, or my replies to them.
    if len({item["id"] for item in items}) < total:
        raise ValueError(
            "got only {} of {} comments".format(len(items), total)
        )
    return items


def waiting_comments(comments, me):
    answered = {c["parent_id"] for c in comments if c["author"]["username"] == me}
    return [
        c
        for c in comments
        if c["author"]["username"] != me and c["id"] not in answered
    ]


def main(argv):
    if len(argv) != 4:
        print("usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME", file=sys.stderr)
        return 2
    base_url, post_id, me = argv[1:]

    try:
        waiting = waiting_comments(fetch_comments(base_url, post_id), me)
    except Exception as error:  # any failure means "unknown", never "nobody"
        print("could not check the thread: {}".format(error), file=sys.stderr)
        return 2

    for comment in waiting:
        print(comment["id"], comment["author"]["username"])
    if not waiting:
        print("nobody is waiting")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
