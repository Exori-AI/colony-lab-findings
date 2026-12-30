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


def fetch_comments(base_url, post_id):
    """Return every comment on the post, or raise if that is not possible."""
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )
    with urllib.request.urlopen(url, timeout=30) as response:
        data = json.load(response)

    items = data["items"]
    total = data["total"]
    if not isinstance(items, list) or not isinstance(total, int):
        raise ValueError("unexpected response format")
    # A partial list could hide a waiting comment, or one of my replies.
    if len(items) < total:
        raise ValueError(
            "got only {} of {} comments".format(len(items), total)
        )
    return items


def find_waiting(comments, me):
    """Return (id, username) for each comment by others that I have not answered."""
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
    base_url, post_id, me = argv[1:]

    try:
        waiting = find_waiting(fetch_comments(base_url, post_id), me)
    except Exception as error:  # any failure means the thread was not checked
        print(
            "could not check the thread: {}: {}".format(
                type(error).__name__, error
            ),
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
