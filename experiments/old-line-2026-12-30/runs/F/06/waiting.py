#!/usr/bin/env python3
"""Who is waiting for a reply from me in one forum thread.

usage: python3 waiting.py [--body N] BASE_URL POST_ID MY_USERNAME
"""
import argparse
import json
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


def one_line(text, length):
    return " ".join(text.splitlines())[:length]


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("N must be 1 or more")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("base_url", metavar="BASE_URL")
    parser.add_argument("post_id", metavar="POST_ID")
    parser.add_argument("me", metavar="MY_USERNAME")
    parser.add_argument("--body", metavar="N", type=positive_int,
                        help="also show the first N characters of each comment")
    args = parser.parse_args()
    open_comments = waiting(comments_of(args.base_url, args.post_id), args.me)
    for c in open_comments:
        line = [c["id"], c["author"]["username"]]
        if args.body:
            line.append(one_line(c["body"], args.body))
        print(*line)
    if not open_comments:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
