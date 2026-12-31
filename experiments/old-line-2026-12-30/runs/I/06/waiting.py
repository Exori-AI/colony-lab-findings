#!/usr/bin/env python3
"""Who is waiting for a reply from me in one forum thread.

usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME [--body N] [--count]

--body N  also show the first N characters of each comment
--count   print only the number of people waiting (--body is then ignored)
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


def positive(text):
    number = int(text)
    if number < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("base_url", metavar="BASE_URL")
    parser.add_argument("post_id", metavar="POST_ID")
    parser.add_argument("me", metavar="MY_USERNAME")
    parser.add_argument("--body", type=positive, metavar="N",
                        help="also show the first N characters of each comment")
    parser.add_argument("--count", action="store_true",
                        help="print only the number of people waiting")
    args = parser.parse_args()
    open_comments = waiting(comments_of(args.base_url, args.post_id), args.me)
    if args.count:
        print(len({c["author"]["username"] for c in open_comments}))
        return
    for c in open_comments:
        fields = [c["id"], c["author"]["username"]]
        if args.body:
            fields.append(" ".join(c["body"].splitlines())[:args.body])
        print(*fields)
    if not open_comments:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
