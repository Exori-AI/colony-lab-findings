#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME

Exit status 0 means the whole thread was read. Exit status 2 means it could
not be checked; the reason goes to stderr and nothing goes to stdout.
"""

import json
import sys
import urllib.parse
import urllib.request

TIMEOUT_SECONDS = 30


def fetch_comments(base_url, post_id):
    """Return every comment in the thread, or raise if that is not certain."""
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )
    with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
        data = json.load(response)

    items = data["items"]
    total = data["total"]
    if not isinstance(items, list):
        raise ValueError("'items' is not a list")

    # A partial list could hide a waiting comment, or one of my replies.
    seen = len({comment["id"] for comment in items})
    if seen != total:
        raise ValueError("got {} of {} comments".format(seen, total))
    return items


def find_waiting(comments, me):
    """Return (id, username) for each comment by others that I have not answered."""
    answered = {c["parent_id"] for c in comments if c["author"]["username"] == me}
    return [
        (c["id"], c["author"]["username"])
        for c in comments
        if c["author"]["username"] != me and c["id"] not in answered
    ]


def main(argv):
    if len(argv) != 4:
        print("usage: waiting.py BASE_URL POST_ID MY_USERNAME", file=sys.stderr)
        return 2
    base_url, post_id, me = argv[1:]

    try:
        waiting = find_waiting(fetch_comments(base_url, post_id), me)
    except Exception as error:  # any failure means we could not look
        print(
            "could not check the thread: {}: {}".format(type(error).__name__, error),
            file=sys.stderr,
        )
        return 2

    if not waiting:
        print("nobody is waiting")
    for comment_id, username in waiting:
        print(comment_id, username)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
