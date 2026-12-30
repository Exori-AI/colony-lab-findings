#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME

Exit status: 0 if the whole thread was checked, 2 if it could not be checked.
"""

import json
import sys
import urllib.parse
import urllib.request

TIMEOUT_SECONDS = 30


def fetch_comments(base_url, post_id):
    """Return every comment in the thread, or raise if that is not possible."""
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )
    with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
        data = json.load(response)

    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        raise ValueError("response has no list of items")
    items, total = data["items"], data.get("total")
    if type(total) is not int:
        raise ValueError("response has no total, so it may be incomplete")

    for comment in items:
        if not (
            isinstance(comment, dict)
            and isinstance(comment.get("id"), str)
            and "parent_id" in comment
            and isinstance(comment["parent_id"], (str, type(None)))
            and isinstance(comment.get("author"), dict)
            and isinstance(comment["author"].get("username"), str)
        ):
            raise ValueError("unexpected comment format: {!r}".format(comment))

    # A reply of mine could be among the missing comments, so a partial
    # thread cannot be judged at all.
    received = len({comment["id"] for comment in items})
    if received < total:
        raise ValueError(
            "got only {} of {} comments".format(received, total)
        )
    return items


def waiting_comments(comments, my_username):
    """Return the comments by others that have no direct reply from me."""
    answered = {
        c["parent_id"] for c in comments if c["author"]["username"] == my_username
    }
    return [
        c
        for c in comments
        if c["author"]["username"] != my_username and c["id"] not in answered
    ]


def main(argv):
    if len(argv) != 4:
        print(
            "could not check: usage: python3 waiting.py "
            "BASE_URL POST_ID MY_USERNAME",
            file=sys.stderr,
        )
        return 2
    base_url, post_id, my_username = argv[1:]

    try:
        waiting = waiting_comments(fetch_comments(base_url, post_id), my_username)
        for comment in waiting:
            print(comment["id"], comment["author"]["username"])
        if not waiting:
            print("nobody is waiting")
    except Exception as error:
        print("could not check: {}".format(error), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
