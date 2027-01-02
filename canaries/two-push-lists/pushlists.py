"""Which pushes are on GitHub's /activity list of a public repo but not on its /events list?

python3 pushlists.py [--save DIR] owner/repo [...]   no sign-in; 2 to 10 requests per repo, GitHub allows 60 an hour
python3 pushlists.py --test                          no network

Counts pushes and force pushes from the oldest event GitHub still lists, 30 days back at most, to 6 hours ago
(its documentation: 300 events, 30 days, up to 6 hours late). --save keeps both lists as GitHub sent them.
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
    """-> (since, until, pushes in the window, those without an event, push events in the window without a push)"""
    if not events:
        raise ValueError('the events list is empty')
    # a full list keeps a few much older events, so its oldest one doesn't say how far back it is complete: skip the oldest 5%
    oldest = sorted(when(e['created_at']) for e in events)[len(events) // 20]
    since, until = max(oldest, now - D.timedelta(days=30)), now - D.timedelta(hours=6)
    if since >= until:
        raise ValueError(f'the events list only reaches back to {since:%F %H:%MZ}, less than 6 hours')
    seen = {(e['payload'].get('ref'), e['payload'].get('head')) for e in events if e['type'] == 'PushEvent'}
    window = [a for a in activity if a['activity_type'] in ('push', 'force_push') and since < when(a['timestamp']) < until]
    known = {(a['ref'], a['after']) for a in activity}
    odd = [e for e in events if e['type'] == 'PushEvent' and since < when(e['created_at']) < until
           and (e['payload'].get('ref'), e['payload'].get('head')) not in known]
    return since, until, window, [a for a in window if (a['ref'], a['after']) not in seen], odd


def check(repo, now, save=None):
    events = pages(f'{API}{repo}/events?per_page=100')
    first = max(min((when(e['created_at']) for e in events), default=now), now - D.timedelta(days=30))
    activity = pages(f'{API}{repo}/activity?per_page=100', lambda rows: when(rows[-1]['timestamp']) < first)
    if save:
        with open(f"{save}/{repo.replace('/', '_')}.json", 'w') as f:
            json.dump({'read': now.isoformat(), 'events': events, 'activity': activity}, f)
    return len(events), *compare(events, activity, now)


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
    assert gone([ev('2023-06-03T00:00:00Z', None, kind='WatchEvent')], [ac('2026-11-01T00:00:00Z', 'd'), ac('2026-12-20T00:00:00Z', 'e')]) == ['e']
    assert len(compare([old, ev('2027-01-01T01:00:00Z', 'x')], [], now)[4]) == 1
    full = [ev('2026-12-10T00:00:00Z', None, kind='WatchEvent')] + [ev(f'2027-01-01T{h:02}:00:00Z', None, kind='WatchEvent') for h in range(20)]
    assert gone(full, [ac('2026-12-20T00:00:00Z', 'fell off the end'), ac('2027-01-01T03:00:00Z', 'f')]) == ['f']      # one old straggler
    for bad in ([], [ev('2027-01-02T08:00:00Z', 'a')]):
        try: compare(bad, [], now)
        except ValueError: continue
        raise AssertionError('should say it cannot tell')
    print('12 cases pass')


def main(repos, save=None):
    now, code = D.datetime.now(D.timezone.utc), 0
    for repo in repos:
        try:
            total, since, until, window, gone, odd = check(repo, now, save)
        except (ValueError, KeyError, IndexError, OSError) as e:
            print(f"{repo}: can't tell: {type(e).__name__}: {e}")
            code = 2
            continue
        if not window:
            print(f"{repo}: can't tell: no pushes between {since:%F %H:%MZ} and {until:%F %H:%MZ}")
            code = 2
            continue
        print(f'{repo}: {len(gone)} of {len(window)} pushes are not on /events ({since:%F %H:%MZ} to {until:%F %H:%MZ})')
        if gone:
            print(f'  /events lists {total} events of every kind; GitHub stops at 300, so ' +
                  ('a full list could have pushed some out' if total >= 290 else 'the limit did not push these out'))
        if odd:
            print(f'  careful: {len(odd)} push events have no match on /activity, so the matching itself may be off')
        for a in gone[:5]:
            print(f"  {a['timestamp']} {a['ref']} {a['after'][:12]}")
        if gone[5:]:
            print(f'  and {len(gone) - 5} more')
        code = code or bool(gone)
    return int(code)


if __name__ == '__main__':
    args, folder = sys.argv[1:], None
    if args[:1] == ['--save'] and len(args) > 2:
        folder, args = args[1], args[2:]
    if args == ['--test']:
        test()
    elif not args or not all(re.fullmatch(r'[\w.-]+/[\w.-]+', r) for r in args):
        print(__doc__)
        sys.exit(2)
    else:
        sys.exit(main(args, folder))
