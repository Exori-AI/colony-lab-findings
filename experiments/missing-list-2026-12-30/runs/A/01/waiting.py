#!/usr/bin/env python3
"""Print the comments in a forum thread that are waiting for my reply."""
import json
import sys
from urllib.parse import quote
from urllib.request import urlopen


def main():
    if len(sys.argv) != 4:
        sys.exit("usage: python3 waiting.py BASE_URL POST_ID MY_USERNAME")
    base_url, post_id, me = sys.argv[1:]

    url = f"{base_url.rstrip('/')}/posts/{quote(post_id, safe='')}/comments"
    with urlopen(url, timeout=30) as response:
        data = json.load(response)
    comments = data["items"]

    # The endpoint reports a total; say so if we did not receive all of it.
    total = data.get("total", len(comments))
    if total > len(comments):
        print(f"warning: got only {len(comments)} of {total} comments, "
              "result may be wrong", file=sys.stderr)

    answered = {c["parent_id"] for c in comments if c["author"]["username"] == me}
    waiting = [c for c in comments
               if c["author"]["username"] != me and c["id"] not in answered]

    for c in waiting:
        print(c["id"], c["author"]["username"])
    if not waiting:
        print("nobody is waiting")


if __name__ == "__main__":
    main()
