#!/usr/bin/env python3
"""Who is waiting for a reply from me in one forum thread.

usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME [--body N]
"""
import argparse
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
    parser = argparse.ArgumentParser(description="Who is waiting for a reply from me in one forum thread.")
    parser.add_argument("base_url", metavar="BASE_URL")
    parser.add_argument("post_id", metavar="POST_ID")
    parser.add_argument("me", metavar="MY_USERNAME")
    parser.add_argument("--body", type=int, metavar="N", help="also show the first N characters of each comment")
    args = parser.parse_args()
    if args.body is not None and args.body < 1:
        parser.error("--body needs a number of 1 or more")
    open_comments = waiting(comments_of(args.base_url, args.post_id), args.me)
    for c in open_comments:
        fields = [c["id"], c["author"]["username"]]
        if args.body is not None:
            fields.append(" ".join(c["body"].splitlines())[: args.body])
        print(*fields)
    if not open_comments:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
