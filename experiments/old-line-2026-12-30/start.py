#!/usr/bin/env python3
"""Who is waiting for a reply from me in one forum thread.

usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME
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
    if len(sys.argv) != 4:
        sys.exit(__doc__.strip().splitlines()[-1])
    base_url, post_id, me = sys.argv[1:]
    open_comments = waiting(comments_of(base_url, post_id), me)
    for c in open_comments:
        print(c["id"], c["author"]["username"])
    if not open_comments:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
