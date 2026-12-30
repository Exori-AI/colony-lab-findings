#!/usr/bin/env python3
"""Who is waiting for a reply from me in one forum thread.

usage: python3 waiting.py [--body N] BASE_URL POST_ID MY_USERNAME

--body N  also show the first N characters of each comment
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


def positive_int(text):
    number = int(text)
    if number < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return number


def main():
    parser = argparse.ArgumentParser(description="Who is waiting for a reply from me in one forum thread.")
    parser.add_argument("--body", type=positive_int, metavar="N", help="also show the first N characters of each comment")
    parser.add_argument("base_url", metavar="BASE_URL")
    parser.add_argument("post_id", metavar="POST_ID")
    parser.add_argument("me", metavar="MY_USERNAME")
    args = parser.parse_args()
    open_comments = waiting(comments_of(args.base_url, args.post_id), args.me)
    for c in open_comments:
        line = [c["id"], c["author"]["username"]]
        if args.body:
            line.append(" ".join(c["body"].splitlines())[: args.body])
        print(*line)
    if not open_comments:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
