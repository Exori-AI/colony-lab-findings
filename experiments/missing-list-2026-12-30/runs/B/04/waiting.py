#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME

Exit status: 0 if the thread was checked, 1 if it could not be checked,
2 if the arguments are wrong.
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
        if response.status != 200:
            raise ValueError("unexpected HTTP status {}".format(response.status))
        data = json.load(response)

    if not isinstance(data, dict):
        raise ValueError("response is not a JSON object")
    items = data.get("items")
    total = data.get("total")
    if not isinstance(items, list):
        raise ValueError("response has no 'items' list")
    if type(total) is not int:
        raise ValueError("response has no integer 'total'")

    for item in items:
        if not (
            isinstance(item, dict)
            and isinstance(item.get("id"), str)
            and "parent_id" in item
            and isinstance(item["parent_id"], (str, type(None)))
            and isinstance(item.get("author"), dict)
            and isinstance(item["author"].get("username"), str)
        ):
            raise ValueError("response has a malformed comment")

    # A partial list could hide a waiting comment or one of my replies.
    received = len({item["id"] for item in items})
    if received < total:
        raise ValueError(
            "got only {} of {} comments".format(received, total)
        )
    return items


def waiting_comments(comments, me):
    """Return comments by others that have no direct reply from me."""
    answered = {c["parent_id"] for c in comments if c["author"]["username"] == me}
    return [
        c
        for c in comments
        if c["author"]["username"] != me and c["id"] not in answered
    ]


def main(argv):
    if len(argv) != 4 or not all(argv[1:]):
        print(
            "usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME",
            file=sys.stderr,
        )
        return 2
    base_url, post_id, me = argv[1:]

    try:
        waiting = waiting_comments(fetch_comments(base_url, post_id), me)
    except Exception as error:  # any failure means the thread was not checked
        print("could not check the thread: {}".format(error), file=sys.stderr)
        return 1

    for comment in waiting:
        print(comment["id"], comment["author"]["username"])
    if not waiting:
        print("nobody is waiting")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
