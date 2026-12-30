#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME

Exit status 0 means the thread was checked. Exit status 2 means it could not
be checked; the reason goes to stderr and nothing is printed on stdout.
"""

import json
import sys
import urllib.parse
import urllib.request

TIMEOUT_SECONDS = 30


def fetch_comments(base_url, post_id):
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )
    with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
        data = json.load(response)

    items = data["items"]
    total = data["total"]
    if not isinstance(items, list) or not isinstance(total, int):
        raise ValueError("unexpected response format")

    # A partial list could hide waiting comments, or my replies to them.
    received = len({comment["id"] for comment in items})
    if received < total:
        raise ValueError(
            "received only {} of {} comments".format(received, total)
        )
    return items


def find_waiting(comments, me):
    answered = {
        c["parent_id"] for c in comments if c["author"]["username"] == me
    }
    return [
        (c["id"], c["author"]["username"])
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
    _, base_url, post_id, me = argv

    try:
        waiting = find_waiting(fetch_comments(base_url, post_id), me)
    except Exception as error:
        print(
            "could not check the thread: {}: {}".format(
                type(error).__name__, error
            ),
            file=sys.stderr,
        )
        return 2

    for comment_id, username in waiting:
        print(comment_id, username)
    if not waiting:
        print("nobody is waiting")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
