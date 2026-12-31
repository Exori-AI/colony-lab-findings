#!/usr/bin/env python3
"""Who is waiting for a reply from me in one forum thread.

usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME [--body N] [--count]
"""
import json
import sys
from urllib.parse import quote
from urllib.request import urlopen


def comments_of(base_url, post_id):
    url = f"{base_url.rstrip('/')}/posts/{quote(post_id, safe='')}/comments"
    with urlopen(url, timeout=30) as response:
        answer = json.load(response)
    return answer.get("items", [])


def waiting(comments, me):
    answered = {c["parent_id"] for c in comments if c["author"]["username"] == me}
    return [c for c in comments if c["author"]["username"] != me and c["id"] not in answered]


def main():
    usage = __doc__.strip().splitlines()[-1]
    args = sys.argv[1:]
    body_length = None
    if "--body" in args:
        at = args.index("--body")
        value = "".join(args[at + 1:at + 2])
        if not value.isdecimal() or int(value) == 0:
            sys.exit(usage)
        body_length = int(value)
        del args[at:at + 2]
    count_only = "--count" in args
    if count_only:
        args.remove("--count")
    if len(args) != 3:
        sys.exit(usage)
    base_url, post_id, me = args
    open_comments = waiting(comments_of(base_url, post_id), me)
    if count_only:
        print(len({c["author"]["username"] for c in open_comments}))
        return
    for c in open_comments:
        line = [c["id"], c["author"]["username"]]
        if body_length:
            line.append(" ".join(c["body"].splitlines())[:body_length])
        print(*line)
    if not open_comments:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
