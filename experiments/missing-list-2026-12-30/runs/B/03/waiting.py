#!/usr/bin/env python3
"""Print who in one forum thread is waiting for a reply from me.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME

Exit status 0 means the whole thread was checked. Any other status means it
was not; the reason goes to stderr and nothing is printed to stdout.
"""

import json
import sys
import urllib.parse
import urllib.request


def fetch_comments(base_url, post_id):
    """Return every comment in the thread, or raise if that can't be done."""
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )
    with urllib.request.urlopen(url, timeout=30) as response:
        data = json.load(response)

    items = data["items"]
    total = data["total"]
    if not isinstance(items, list) or type(total) is not int:
        raise ValueError("unexpected response format")

    # A partial list could hide a waiting comment, or hide my reply to one.
    seen = len({item["id"] for item in items})
    if seen < total:
        raise ValueError(
            "the server returned only {} of {} comments".format(seen, total)
        )
    return items


def find_waiting(comments, me):
    """Return (id, username) for each comment by others that I haven't answered."""
    rows = [(c["id"], c["parent_id"], c["author"]["username"]) for c in comments]
    if not all(isinstance(username, str) for _, _, username in rows):
        raise ValueError("unexpected response format")

    answered = {parent for _, parent, username in rows if username == me}
    return [
        (comment_id, username)
        for comment_id, _, username in rows
        if username != me and comment_id not in answered
    ]


def main(argv):
    if len(argv) != 4:
        print("usage: waiting.py BASE_URL POST_ID MY_USERNAME", file=sys.stderr)
        return 2
    base_url, post_id, me = argv[1:]

    try:
        waiting = find_waiting(fetch_comments(base_url, post_id), me)
    except Exception as error:
        print(
            "could not check the thread: {}: {}".format(type(error).__name__, error),
            file=sys.stderr,
        )
        return 1

    if not waiting:
        print("nobody is waiting")
    for comment_id, username in waiting:
        print(comment_id, username)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
