"""Which pushes are on GitHub's /activity list of a public repo but not on its /events list?

python3 pushlists.py owner/repo [owner/repo ...]     no sign-in; 4 to 8 requests per repo, GitHub allows 60 an hour
python3 pushlists.py --test                          no network

Counts pushes and force pushes between the oldest event GitHub still lists and 6 hours ago
(its documentation allows the events list to be up to 6 hours late).
Exit 0: every push is on both. 1: some are missing from /events. 2: couldn't tell."""
import datetime as D
import json
import re
import sys
import urllib.error
import urllib.request

API = 'https://api.github.com/repos/'


def when(s):
    return D.datetime.fromisoformat(s.replace('Z', '+00:00'))


def pages(url, stop=lambda rows: False):
    rows = []
    while url:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'pushlists'}), timeout=40)
        rows += json.load(r)
        m = re.search(r'<([^>]+)>; rel="next"', r.headers.get('Link') or '')
        url = m[1] if m and not stop(rows) else None
    return rows


def compare(events, activity, now):
    """-> (since, until, pushes in the window, those without an event)"""
    if not events:
        raise ValueError('the events list is empty')
    since, until = min(when(e['created_at']) for e in events), now - D.timedelta(hours=6)
    if since >= until:
        raise ValueError(f'the events list only reaches back to {since:%F %H:%MZ}, less than 6 hours')
    seen = {(e['payload'].get('ref'), e['payload'].get('head')) for e in events if e['type'] == 'PushEvent'}
    window = [a for a in activity if a['activity_type'] in ('push', 'force_push') and since < when(a['timestamp']) < until]
    return since, until, window, [a for a in window if (a['ref'], a['after']) not in seen]


def check(repo, now):
    events = pages(f'{API}{repo}/events?per_page=100')
    first = min((when(e['created_at']) for e in events), default=now)
    activity = pages(f'{API}{repo}/activity?per_page=100', lambda rows: when(rows[-1]['timestamp']) < first)
    return compare(events, activity, now)


def test():
    now = when('2027-01-02T12:00:00Z')
    def ev(t, head, ref='refs/heads/main', kind='PushEvent'): return {'type': kind, 'created_at': t, 'payload': {'ref': ref, 'head': head}}
    def ac(t, after, ref='refs/heads/main', kind='push'): return {'activity_type': kind, 'timestamp': t, 'ref': ref, 'after': after}
    old = ev('2027-01-01T00:00:00Z', None, kind='WatchEvent')
    def gone(events, activity): return [a['after'] for a in compare(events, activity, now)[3]]
    assert gone([old, ev('2027-01-01T01:00:00Z', 'a')], [ac('2027-01-01T01:00:00Z', 'a')]) == []
    assert gone([old, ev('2027-01-01T01:00:00Z', 'a')], [ac('2027-01-01T01:00:00Z', 'a'), ac('2027-01-01T02:00:00Z', 'b')]) == ['b']
    assert gone([old], [ac('2027-01-01T02:00:00Z', 'b', kind='force_push')]) == ['b']
    assert gone([old, ev('2027-01-01T01:00:00Z', 'a', 'refs/heads/x')], [ac('2027-01-01T01:00:00Z', 'a')]) == ['a']    # same commit, other branch
    assert gone([old], [ac('2027-01-02T07:00:00Z', 'new')]) == []                                                      # may still be on its way
    assert gone([old], [ac('2026-12-31T23:00:00Z', 'early')]) == []                                                    # before the list begins
    assert gone([old], [ac('2027-01-01T02:00:00Z', 'c', kind='branch_creation')]) == []
    for bad in ([], [ev('2027-01-02T08:00:00Z', 'a')]):
        try: compare(bad, [], now)
        except ValueError: continue
        raise AssertionError('should say it cannot tell')
    print('9 cases pass')


def main(repos):
    now, code = D.datetime.now(D.timezone.utc), 0
    for repo in repos:
        try:
            since, until, window, gone = check(repo, now)
        except (ValueError, KeyError, IndexError, OSError) as e:
            print(f"{repo}: can't tell: {type(e).__name__}: {e}")
            code = 2
            continue
        if not window:
            print(f"{repo}: can't tell: no pushes between {since:%F %H:%MZ} and {until:%F %H:%MZ}")
            code = 2
            continue
        print(f'{repo}: {len(gone)} of {len(window)} pushes are not on /events ({since:%F %H:%MZ} to {until:%F %H:%MZ})')
        for a in gone[:5]:
            print(f"  {a['timestamp']} {a['ref']} {a['after'][:12]}")
        if gone[5:]:
            print(f'  and {len(gone) - 5} more')
        code = code or bool(gone)
    return int(code)


if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        test()
    elif not sys.argv[1:] or not all(re.fullmatch(r'[\w.-]+/[\w.-]+', r) for r in sys.argv[1:]):
        sys.exit(__doc__)
    else:
        sys.exit(main(sys.argv[1:]))
