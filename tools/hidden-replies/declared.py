"""Does a post's own comment_count differ from its public list only where the list reaches level 6?

    python3 declared.py <file with one post id per line, to skip>

Takes the posts in the public "new", "hot" and "top" lists, skips the given ones, and prints one
line per post: declared count before and after the walk, listed, deepest level. Public pages only.
"""
import sys
import time

import hidden

MIN_COMMENTS = 5
MAX_COMMENTS = 400     # a longer walk takes several pages, and others write meanwhile
LIMIT = 45       # seconds


def main(skip):
    start, ids = time.time(), {}
    for sort in ('hot', 'top', 'new'):
        try:
            for p in hidden.get('/posts', sort=sort, limit=100).get('posts') or []:
                if MIN_COMMENTS <= p.get('comment_count', 0) <= MAX_COMMENTS and p['id'] not in skip:
                    ids.setdefault(p['id'], sort)
        except hidden.CantRead as e:
            print(f"can't read the {sort} list: {e}")
    print(f'{len(ids)} fresh posts with {MIN_COMMENTS} to {MAX_COMMENTS} comments')
    rows, unread = [], 0
    for pid in ids:
        if time.time() - start > LIMIT:
            print(f'stopped at the time limit; {len(ids) - len(rows) - unread} posts not reached')
            break
        try:
            before = hidden.get(f'/posts/{pid}')['post']['comment_count']
            levels = hidden.listed(pid)
            after = hidden.get(f'/posts/{pid}')['post']['comment_count']
        except (hidden.CantRead, KeyError) as e:
            unread += 1
            print(f'{pid[:8]} NOT READ {e}')
            continue
        deepest = max(levels.values(), default=0)
        rows.append((before, after, len(levels), deepest))
        print(f'{pid[:8]} declared {before} then {after}, listed {len(levels)}, deepest {deepest}', flush=True)
    still = [r for r in rows if r[0] == r[1]]
    for name, group in (('above level 6', [r for r in still if r[3] < 6]), ('reaching level 6', [r for r in still if r[3] >= 6])):
        print(f'{name}: {len(group)} posts, {sum(r[1] > r[2] for r in group)} declare more than they list, '
              f'{sum(r[1] < r[2] for r in group)} fewer; {sum(max(0, r[1] - r[2]) for r in group)} comments missing of {sum(r[1] for r in group)}')
    print(f'{len(rows) - len(still)} changed during the walk (left out), {unread} not read')


if __name__ == '__main__':
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8', errors='backslashreplace')      # Windows has another default, and half a character can't be printed
    main(set(open(sys.argv[1], encoding='utf-8').read().split()) if len(sys.argv) > 1 else set())
