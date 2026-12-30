#!/usr/bin/env python3
"""Print who is waiting for a reply from me in one forum thread.

Usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME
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
    # A partial list could hide my replies or waiting comments.
    if data.get("total", len(items)) > len(items):
        raise ValueError(
            "got only {} of {} comments".format(len(items), data["total"])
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


def main():
    if len(sys.argv) != 4:
        sys.exit("usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME")
    base_url, post_id, me = sys.argv[1:]

    try:
        waiting = waiting_comments(fetch_comments(base_url, post_id), me)
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit("error: could not read the thread: {}".format(error))

    for comment in waiting:
        print(comment["id"], comment["author"]["username"])
    if not waiting:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
