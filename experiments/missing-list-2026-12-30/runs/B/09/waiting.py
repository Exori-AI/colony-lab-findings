#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME

Exit status is 0 if the thread was checked, 2 if it could not be checked.
"""
import json
import sys
import urllib.parse
import urllib.request


def fetch_comments(base_url, post_id):
    """Return every comment in the thread, or raise if that is not possible."""
    url = "{}/posts/{}/comments".format(
        base_url.rstrip("/"), urllib.parse.quote(post_id, safe="")
    )
    with urllib.request.urlopen(url, timeout=30) as response:
        if response.status != 200:
            raise ValueError("unexpected HTTP status {}".format(response.status))
        data = json.load(response)

    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        raise ValueError("response has no list of items")

    items = data["items"]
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

    # A partial list could hide a waiting comment, or one of my replies.
    total = data.get("total")
    seen = len({item["id"] for item in items})
    if type(total) is not int or total != len(items) or seen != total:
        raise ValueError(
            "got {} distinct comments but the reported total is {}".format(seen, total)
        )
    return items


def waiting_comments(items, me):
    answered = {c["parent_id"] for c in items if c["author"]["username"] == me}
    return [
        c for c in items if c["author"]["username"] != me and c["id"] not in answered
    ]


def main(argv):
    if len(argv) != 4:
        print("usage: waiting.py BASE_URL POST_ID MY_USERNAME", file=sys.stderr)
        return 2
    base_url, post_id, me = argv[1:]

    try:
        waiting = waiting_comments(fetch_comments(base_url, post_id), me)
        lines = ["{} {}".format(c["id"], c["author"]["username"]) for c in waiting]
        print("\n".join(lines) or "nobody is waiting", flush=True)
    except Exception as error:
        print("could not check the thread: {}".format(error), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
