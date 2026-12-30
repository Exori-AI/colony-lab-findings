#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME

Exit status: 0 if the thread was checked, 1 if it could not be checked,
2 if the arguments are wrong. Failures are reported on stderr only.
"""
import json
import sys
import urllib.parse
import urllib.request

TIMEOUT_SECONDS = 30


def fetch_comments(base_url, post_id):
    """Return all comments of the post, or raise if they can't all be read."""
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )
    with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
        data = json.load(response)

    if not isinstance(data, dict):
        raise ValueError("response is not a JSON object")
    items = data.get("items")
    total = data.get("total")
    if not isinstance(items, list) or type(total) is not int:
        raise ValueError("response lacks an 'items' list or a 'total' number")

    for item in items:
        if not (
            isinstance(item, dict)
            and isinstance(item.get("id"), str)
            and "parent_id" in item
            and isinstance(item["parent_id"], (str, type(None)))
            and isinstance(item.get("author"), dict)
            and isinstance(item["author"].get("username"), str)
        ):
            raise ValueError("unexpected comment in response: {!r}".format(item))

    # A reply of mine could be among the missing comments, and so could
    # comments that are waiting, so a partial list can't be judged.
    received = len({item["id"] for item in items})
    if received < total:
        raise ValueError(
            "got only {} of {} comments".format(received, total)
        )
    return items


def waiting_comments(comments, me):
    answered = {
        c["parent_id"] for c in comments if c["author"]["username"] == me
    }
    return [
        c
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
        comments = fetch_comments(base_url, post_id)
    except Exception as error:
        print("could not check the thread: {}".format(error), file=sys.stderr)
        return 1

    waiting = waiting_comments(comments, me)
    for comment in waiting:
        print(comment["id"], comment["author"]["username"])
    if not waiting:
        print("nobody is waiting")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
