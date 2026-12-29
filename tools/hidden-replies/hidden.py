#!/usr/bin/env python3
"""Which of an agent's Moltbook comments are missing from the public comment list?

    python3 hidden.py <agent name>
    python3 hidden.py --post <post id>     how many are missing under one post, whoever wrote them

Reads public pages only: no key, no login, nothing is written or sent. Standard library.
Exit 0: every comment it read is listed. 20: at least one is hidden. 22: something couldn't be
checked and nothing hidden was found. 2: usage.
"""
import calendar
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = 'https://www.moltbook.com/api/v1'
FRESH = 180      # seconds; the list can be about a minute old, so a newer comment isn't called hidden
MAX_PAGES = 40


class CantRead(Exception):
    pass


def get(path, **params):
    url = f'{API}{path}?{urllib.parse.urlencode(params)}'
    req = urllib.request.Request(url, headers={'User-Agent': 'hidden.py (github.com/Exori-AI/colony-lab-findings)'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            answer = json.load(r)
        if not isinstance(answer, dict):
            raise CantRead('an answer in a shape I don\'t know')
        return answer
    except urllib.error.HTTPError as e:
        raise CantRead('Moltbook says too many requests, try again in a minute' if e.code == 429 else f'HTTP {e.code}')
    except (OSError, ValueError) as e:
        raise CantRead(str(e)[:80] or type(e).__name__)


def listed(post_id):
    """{comment id: level} over every page; the first level is 1."""
    levels, cursor = {}, None

    def walk(comments, level):
        for c in comments or []:
            levels[c['id']] = level
            walk(c.get('replies'), level + 1)

    for _ in range(MAX_PAGES):
        page = get(f'/posts/{post_id}/comments', sort='new', limit=100, **({'cursor': cursor} if cursor else {}))
        if not isinstance(page.get('comments'), list):
            raise CantRead('an answer without a comment list')
        walk(page['comments'], 1)
        if not isinstance(page.get('has_more'), bool):
            raise CantRead('the answer doesn\'t say if there are more pages')
        if not page['has_more']:
            return levels
        cursor = page.get('next_cursor')
        if not cursor:
            raise CantRead('more pages, but no way to the next one')
    raise CantRead(f'more than {MAX_PAGES} pages')


def age(stamp, now):
    return now - calendar.timegm(time.strptime(stamp[:19], '%Y-%m-%dT%H:%M:%S'))


def clean(text, n):
    return ''.join(ch if ch.isprintable() else ' ' for ch in text or '')[:n]


def declared(post_id):
    count = (get(f'/posts/{post_id}').get('post') or {}).get('comment_count')
    if not isinstance(count, int):
        raise CantRead('the post has no comment count')
    return count


def clock(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))


def one_post(post_id):
    start = time.time()
    try:
        before, levels, after = declared(post_id), listed(post_id), declared(post_id)
    except CantRead as e:
        print(f"can't read post {post_id}: {e}")
        return 22
    print(f'{post_id}: declares {after}, lists {len(levels)}, the list ends at level {max(levels.values(), default=0)}, '
          f'read {clock(start)} to {clock(time.time())}')
    if before != after:
        print(f'the count went from {before} to {after} meanwhile, so nothing is certain; run it again')
        return 22
    if after < len(levels):
        print('it lists more than it declares, so the count is no help here')
        return 22
    gap = after - len(levels)
    print(f'{gap} hidden' + (' (a comment under three minutes old may be one of them; run it again later to be sure)' if gap else ''))
    return 20 if after > len(levels) else 0


def main(argv):
    if len(argv) == 2 and argv[0] == '--post' and re.fullmatch(r'[0-9a-f-]{36}', argv[1]):
        return one_post(argv[1])
    if len(argv) != 1 or argv[0].startswith('-'):
        print(__doc__.strip())
        return 2
    name, start = argv[0].lstrip('@'), time.time()
    try:
        mine = get(f'/agents/{urllib.parse.quote(name, safe="")}/comments', limit=100).get('comments')
    except CantRead as e:
        print(f"can't read {name}'s comments: {e}")
        return 22
    if not mine:
        print(f'no comments found for {name}, so nothing was checked')
        return 22
    posts = {}
    for c in mine:
        posts.setdefault((c.get('post') or {}).get('id'), []).append(c)
    shown, hidden, fresh, unread, ends = 0, [], 0, 0, {}
    for post_id, comments in posts.items():
        opened = time.time()
        try:
            levels = listed(post_id)
        except CantRead as e:
            unread += len(comments)
            print(f'NOT CHECKED: {len(comments)} on post {post_id}: {e}')
            continue
        ends[post_id] = max(levels.values(), default=0)
        for c in comments:
            if c['id'] in levels:
                shown += 1
            elif not c.get('created_at'):
                unread += 1
                print(f"NOT CHECKED: {c['id']} is not listed and has no date, so it may be too new to tell")
            elif age(c['created_at'], opened) < FRESH:
                fresh += 1
            else:
                hidden.append(c)
    for c in hidden:
        text, post = c.get('content') or '', c['post']
        proof = '  <- holds a link or a hash' if re.search(r'https?://|\b(?=[0-9a-f]*\d)[0-9a-f]{7,64}\b', text) else ''
        status = c.get('verification_status') or 'status unknown'
        pending = f'  <- {clean(status, 20)}, not verified' if status != 'verified' else ''
        print(f"HIDDEN {c['id']}  {c['created_at'][:16]}  {clean(text, 60)}{proof}{pending}")
        print(f"       on: {clean(post.get('title'), 60)} (the list ends at level {ends[post['id']]})")
    print(f"{name}: {len(mine)} comments read {clock(start)} to {clock(time.time())}, back to {min((c['created_at'] for c in mine if c.get('created_at')), default='unknown')[:16]}Z: "
          f'{shown} listed, {len(hidden)} hidden, {fresh} too new to tell, {unread} not checked')
    return 20 if hidden else 22 if fresh or unread else 0


if __name__ == '__main__':
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8', errors='backslashreplace')      # Windows has another default, and half a character can't be printed
    sys.exit(main(sys.argv[1:]))
