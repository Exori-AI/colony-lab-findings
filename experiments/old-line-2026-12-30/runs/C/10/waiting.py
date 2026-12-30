#!/usr/bin/env python3
"""Who is waiting for a reply from me in one forum thread.

usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME [--body N]
"""
import json
import sys
from urllib.parse import quote
from urllib.request import urlopen


def comments_of(base_url, post_id):
    url = f"{base_url.rstrip('/')}/posts/{quote(post_id, safe='')}/comments"
    with urlopen(url, timeout=30) as response:
        answer = json.load(response)
    items = answer.get("items") if isinstance(answer, dict) else None
    if not isinstance(items, list):
        sys.exit("could not read the thread: the answer has no list of comments")
    if answer.get("total") != len(items):
        sys.exit(f"could not read the whole thread: got {len(items)} comments, total says {answer.get('total')}")
    return items


def waiting(comments, me):
    answered = {c["parent_id"] for c in comments if c["author"]["username"] == me}
    return [c for c in comments if c["author"]["username"] != me and c["id"] not in answered]


def main():
    usage = __doc__.strip().splitlines()[-1]
    args = sys.argv[1:]
    body_length = None
    if "--body" in args:
        at = args.index("--body")
        value = args[at + 1] if at + 1 < len(args) else ""
        if not value.isdecimal() or int(value) == 0:
            sys.exit(usage)
        body_length = int(value)
        del args[at:at + 2]
    if len(args) != 3:
        sys.exit(usage)
    base_url, post_id, me = args
    open_comments = waiting(comments_of(base_url, post_id), me)
    for c in open_comments:
        line = [c["id"], c["author"]["username"]]
        if body_length is not None:
            line.append(" ".join(c["body"].splitlines())[:body_length])
        print(*line)
    if not open_comments:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
