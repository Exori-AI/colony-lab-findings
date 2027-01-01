#!/usr/bin/env python3
"""cutwatch.py: a Claude Code hook. Copies your data files when a session starts, says what is gone from them after each answer, and what went between two sessions.

As a hook (SessionStart and Stop) it reads the event from stdin.
By hand:  cutwatch.py --session ID    compare now with the copies from that session's start, and with how it was before if something was gone then
          cutwatch.py --last          the same for the newest session
          cutwatch.py --about FILE    what went on the way to this version of the file, also when the copies are deleted

exit 0   nothing gone          20  something is gone, in that session or between the one before and its start
     21  nothing is gone, but a new file has fewer of the rows of the file it looks made from
     22  no copies for that session, no data file at its start, or a file couldn't be compared and nothing else is gone, or (--about) no note on this version
     2   usage
"""
import hashlib, json, os, re, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutcheck as cc

KINDS = ('.jsonl', '.json', '.csv', '.tsv')
SKIP = {'node_modules', '__pycache__', 'venv', 'env', 'site-packages', 'dist', 'build', 'target'}
STORE = os.environ.get('CUTWATCH_DIR') or os.path.expanduser('~/.claude/cutwatch')
FILE_MB = float(os.environ.get('CUTWATCH_FILE_MB', 100))
ALL_MB = float(os.environ.get('CUTWATCH_ALL_MB', 500))
DAYS = float(os.environ.get('CUTWATCH_DAYS', 7))
MAX_SEEN = 50000
MAX_IDS = 10000

def there(p):
    """-> True, False, or None if I can't look, in a locked folder for example"""
    try:
        os.stat(p)
        return True
    except (FileNotFoundError, NotADirectoryError):
        return False
    except OSError:
        return None

def data_files(root, shut=None):
    """-> ([relative paths], True if the walk was cut short). Puts what it can't open in shut, a folder with a slash at the end."""
    out, seen = [], 0
    shut = [] if shut is None else shut
    for d, dirs, files in os.walk(root, onerror=lambda e: there(e.filename) is not False and shut.append(os.path.join(os.path.relpath(e.filename, root), ''))):
        dirs[:] = sorted(x for x in dirs if x not in SKIP and not x.startswith('.'))
        for f in sorted(files):
            seen += 1
            if seen > MAX_SEEN:
                return out, True
            p = os.path.join(d, f)
            if f.lower().endswith(KINDS) and not f.startswith('.'):
                if os.path.isfile(p):
                    out.append(os.path.relpath(p, root))
                elif there(p) is None:
                    shut.append(os.path.relpath(p, root))
    return out, False

def digest(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def stamp(p):
    s = os.stat(p)
    return [s.st_size, s.st_mtime_ns, s.st_ctime_ns]       # a tool can set mtime back, but not ctime

def untouched(now, was):
    return os.name != 'nt' and now == was       # on Windows ctime is the day the file was made, so there every file is read

def folder(session):
    return os.path.join(STORE, re.sub(r'[^A-Za-z0-9_-]', '_', session))

def save(d, rec):
    tmp = os.path.join(d, 'record.tmp')
    with open(tmp, 'w') as f:
        json.dump(rec, f)
    os.replace(tmp, os.path.join(d, 'record.json'))

def note(session, root, found):
    """One line per loss in gone.jsonl. -> what to add to the message if that fails. It has names of rows and the short examples from the message, and stays when the copies go."""
    p = os.path.join(STORE, 'gone.jsonl')
    try:
        f = os.fdopen(os.open(p, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600), 'a')
        with f:
            for name, _, line, _, more in found:
                if more:
                    f.write(json.dumps({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'session': session, 'file': os.path.join(root, name),
                                        'says': line.split('. Copy: ')[0], **more, 'gone': more['gone'][:MAX_IDS], 'n': len(more['gone'])}) + '\n')
    except OSError as e:                        # can't open it, or the disk is full
        return f"\nI can't write this down in gone.jsonl ({e.strerror}), so --about won't know it"
    return ''

def notes_kept():
    """-> (the notes, how many lines aren't one, cut off for example)"""
    out, bad = [], 0
    try:
        with open(os.path.join(STORE, 'gone.jsonl')) as f:
            for x in f:
                try:
                    out += [json.loads(x)] if x.strip() else []
                except ValueError:
                    bad += 1
    except FileNotFoundError:
        pass
    return out, bad

def about(path):
    """-> (the notes that lead to this version, newest first, each with the rows that were gone earlier in that session and are back, the number of lines it can't read)"""
    notes, bad = notes_kept()
    shas, out = {digest(path)}, []
    for i, n in reversed(list(enumerate(notes))):       # each step back is also a step back in time
        if n['after'] in shas:
            out.append((n, back(n, notes[:i])))
            shas.add(n['before'])
    return out, bad

def back(n, earlier):
    """-> [(note, rows)]: gone at an earlier stop, measured from the same copy, and not gone in n"""
    if n['n'] > len(n['gone']):     # not all names were kept, so a missing name says nothing
        return []
    same = [x for x in earlier if all(x[k] == n[k] for k in ('session', 'file', 'before'))]
    out = [(x, [g for g in x['gone'] if g not in set(n['gone'])]) for x in same]
    return [x for x in out if x[1]]

def last_file(root):
    return os.path.join(STORE, f'last-{hashlib.sha256(root.encode()).hexdigest()[:16]}.json')

def row_sums(a, fields):
    """A short hash of each row, of these fields only, so that a new column doesn't count"""
    return [hashlib.sha256(json.dumps({f: x for f, x in r.items() if f in fields}, sort_keys=True).encode()).hexdigest()[:16] for r in a]

def words_in(r, fields):
    return sum(len(r.get(f, '').split()) for f in fields)

def rows_in(p):
    """-> the number of rows, the fields, the id field with the ids and the number of words in each row, or without an id a hash of each row. rows is None if it isn't a list of rows."""
    try:
        a = cc.load(p)
    except cc.Cannot as e:
        return {'rows': 0 if str(e).endswith(': no rows') or not os.path.getsize(p) else None, 'key': None, 'ids': None, 'fields': None, 'sums': None, 'words': None}
    key = None
    if len(a) <= MAX_IDS:
        many = {f: len({r[f] for r in a}) for f in ids(a, a)}
        key = max(many, key=many.get, default=None)         # some rows may share an id, as in split
        if key and many[key] * 2 < len(a):
            key = None
    fields = None if len(a) > MAX_IDS else sorted({f for r in a for f in r})
    return {'rows': len(a), 'key': key, 'ids': [r[key] for r in a] if key else None, 'fields': fields,
            'sums': row_sums(a, set(fields)) if fields and not key else None, 'words': [words_in(r, fields) for r in a] if key else None}

def shorter(was, rows, have):
    """-> [(id, words then, words now)] of the rows with fewer words in the fields of then. Only ids that name one row, then and now."""
    if not was.get('words'):        # an older cutwatch wrote it
        return []
    once, now = cc.Counter(was['ids']), {r.get(was['key'], ''): r for r in rows}
    out = [(x, n, words_in(now[x], was['fields'])) for x, n in zip(was['ids'], was['words']) if once[x] == have[x] == 1]
    return [(cc.label((x,)), n, m) for x, n, m in out if m < n]

def fewer(was, p, now):
    """-> (what is gone, in words, [names of the rows]) or None. Rows, and with an id how many words are in them: there is nothing left to compare the fields with."""
    if now['rows'] is None:
        return f"had {was['rows']} rows, and I can't read it now", []
    if was['ids'] and now['rows']:
        rows = cc.load(p)
        have = cc.Counter(r.get(was['key'], '') for r in rows)
        if set(have) != {''}:                   # the field is still there
            lost = [cc.label((x,)) for x in (cc.Counter(was['ids']) - have).elements()]
            says = [f"{len(lost)} of {was['rows']} rows gone (by {was['key']}, first: {', '.join(lost[:3])})"] if lost else []
            less = shorter(was, rows, have)
            if less:
                says.append('{} {} fewer words than before (first: {}, {} then, {} now)'.format(len(less), 'row has' if len(less) == 1 else 'rows have', *less[0]))
            return ('; '.join(says), lost) if says else None
    says, lost = f"{was['rows']} rows then, {now['rows']} now", []
    if was.get('sums') and now['rows']:
        left = cc.Counter(row_sums(cc.load(p), set(was['fields'])))
        for n, x in enumerate(was['sums'], 1):
            if left[x]:
                left[x] -= 1
            else:
                lost.append(f'row {n}')
        if lost:
            says += f"; {len(lost)} of the old ones gone{' or changed' * any(left.values())} (no id to go by, first: {', '.join(lost[:3])})"
    if now['rows'] < was['rows'] or lost:
        return says, lost if now['rows'] else [cc.label((x,)) for x in was['ids'] or []] or [f'row {n + 1}' for n in range(len(was.get('sums') or []))]

def last_state(root):
    """-> (how it was when cutwatch last looked in this folder, or None, why it can't tell or '')"""
    try:
        with open(last_file(root)) as f:
            return json.load(f), ''
    except FileNotFoundError:
        return None, ''
    except (OSError, ValueError) as e:
        return None, f"what went before this session (I can't read {os.path.basename(last_file(root))}: {getattr(e, 'strerror', None) or 'not JSON'})"

def since_last(session, root, names, before=None):
    """Compares each file with how it was when cutwatch last looked in this folder. -> (losses, as in look, what keeps how it is now)

    Call the second one when the losses have been told: after that they are never found again.
    Puts {name: [how it was, the line, the end of the line]} of the losses in before."""
    last, unread = last_state(root)
    last = last or {'at': None, 'session': session, 'files': {}}
    old, files, out = last['files'], {}, []
    def lose(name, was, now, says, more):
        end = f', since {was.get("at", last["at"])}{copy_from(last["session"], name, was["sha"])}'
        out.append((name, now, f'{name}: {says}{end}', True, more))
        if before is not None:
            before[name] = [was, out[-1][2], end]
    for name in names:
        p, was = os.path.join(root, name), old.get(name)
        try:
            now = {'stamp': stamp(p)}
            if now['stamp'][0] > FILE_MB * 1e6:
                continue
            if was and 'words' in was and untouched(now['stamp'], was['stamp']):      # not in it if an older cutwatch wrote it
                files[name] = was
                continue
            now['sha'] = digest(p)
            now.update({k: was[k] for k in ('rows', 'key', 'ids', 'fields', 'sums', 'words')} if was and 'words' in was and was['sha'] == now['sha'] else rows_in(p))
            files[name] = now
            if was and was['rows'] and now['rows'] is None:     # keep the last version it could read, to compare with later
                files[name] = {**was, 'stamp': now['stamp'], 'bad': now['sha'], 'at': was.get('at', last['at'])}
                if now['sha'] == was.get('bad'):
                    continue
            less = fewer(was, p, now) if was and was['rows'] and was['sha'] != now['sha'] else None
        except (OSError, cc.Cannot):
            continue
        if less:
            lose(name, was, now['sha'], less[0], {'before': was['sha'], 'after': now['sha'], 'gone': less[1]})
    for name, was in old.items():
        if there(os.path.join(root, name)) is not False:
            files.setdefault(name, was)         # not looked at this time, too big or locked for example
        elif was['rows'] and was['sha'] not in (x['sha'] for x in files.values()):
            lose(name, was, 'no file', f'the file is gone, it had {was["rows"]} rows', {'before': was['sha'], 'after': None, 'gone': []})
    def keep():
        if unread and 'not JSON' not in unread:         # locked for example: it may open next time, and then it knows what went
            return
        tmp = f'{last_file(root)}.{os.getpid()}.tmp'
        with os.fdopen(os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), 'w') as f:
            json.dump({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'session': session, 'files': files}, f)
        os.replace(tmp, last_file(root))
    return out, keep

def lost_before(rec):
    """What was gone when this session started, measured again. -> ([lines still true], [lines that aren't])"""
    still, put_right = [], []
    for name, (was, line, end) in rec.get('before', {}).items():       # not in it if an older cutwatch wrote it
        p = os.path.join(rec['root'], name)
        try:
            less = None if digest(p) == was['sha'] else fewer(was, p, rows_in(p))
        except FileNotFoundError:
            less = [f'the file is gone, it had {was["rows"]} rows']
        except (OSError, cc.Cannot):
            less = [f"had {was['rows']} rows, and I can't read it now"]
        if less:
            still.append(f'{name}: {less[0]}{end}')
        else:
            put_right.append(line.split('. Copy: ')[0])
    return still, put_right

def receipt(d, sha):
    """The checksum the copy had when it was made, the day it was made, and the day before which no session start deletes it"""
    day = lambda t: time.strftime('%Y-%m-%d', time.gmtime(t))
    kept = os.path.getmtime(os.path.join(d, 'record.json')) + DAYS * 86400
    return f"\n  sha256 of the copy: {sha[:16]}, made {day(os.path.getmtime(os.path.join(d, 'files')))}, kept at least until {day(kept)}"

def copy_from(session, name, sha):
    """The copy that session made at its start, if it is of this same version"""
    d = folder(session)
    try:
        with open(os.path.join(d, 'record.json')) as f:
            x = json.load(f)['files'][name]
    except (OSError, ValueError, KeyError):
        return ''
    return f". Copy: {os.path.join(d, x['copy'])}{receipt(d, sha)}" if x['sha'] == sha else ''

def forget_old(but):
    for x in os.listdir(STORE):
        d = os.path.join(STORE, x)
        r = os.path.join(d, 'record.json')      # missing if the session was killed while copying
        if d != but and os.path.isdir(d) and time.time() - os.path.getmtime(r if os.path.isfile(r) else d) > DAYS * 86400:
            shutil.rmtree(d, ignore_errors=True)

def start(session, root):
    """Copies the data files once per session. -> (what to say, or None, what to do once it is said, or None)"""
    d = folder(session)
    if os.path.exists(os.path.join(d, 'record.json')):
        return None, None
    os.makedirs(os.path.join(d, 'files'), mode=0o700, exist_ok=True)
    os.chmod(d, 0o700)              # makedirs gives the mode to the last folder only
    forget_old(d)
    shut = []
    names, short = data_files(root, shut)
    rec = {'root': root, 'files': {}, 'not_watched': shut, 'told': [], 'new': {}, 'before': {}}
    total = 0
    for n, name in enumerate(names):
        p = os.path.join(root, name)
        try:
            size = os.path.getsize(p)
            if size > FILE_MB * 1e6 or total + size > ALL_MB * 1e6:
                rec['not_watched'].append(name)
                continue
            copy = f'files/{n}{os.path.splitext(name)[1].lower()}'
            s = stamp(p)
            shutil.copyfile(p, os.path.join(d, copy))
            rec['files'][name] = {'copy': copy, 'stamp': s, 'sha': digest(os.path.join(d, copy))}
            total += size
        except OSError:
            rec['not_watched'].append(name)
    if short:
        rec['not_watched'].append(f'anything after the first {MAX_SEEN} files')
    unread = last_state(root)[1]
    if unread:
        rec['not_watched'].append(unread)
    save(d, rec)
    less, keep = since_last(session, root, list(rec['files']), rec['before'])
    unwritten = ''
    if less:
        rec['untold'] = 'Before this session started:\n' + '\n'.join('- ' + x[2] for x in less)
        save(d, rec)
        unwritten = note(session, root, less)
    def told():
        keep()
        if rec.pop('untold', ''):
            save(d, rec)
    if not names and not rec['not_watched'] and not less:
        return None, told
    say = f"cutwatch: copied {len(rec['files'])} data file{'s' * (len(rec['files']) != 1)} ({total / 1e6:.1f} MB) to {d}"
    if rec['not_watched']:
        say += f"\nNOT watched, too big or unreadable: {listed(rec['not_watched'])}"
    if less:
        say += '\n' + rec['untold'] + unwritten
    return say, told

def listed(names, n=5):
    return ', '.join(names[:n]) + (f' and {len(names) - n} more' if len(names) > n else '')

def ids(a, b):
    """The fields that look like an id and are filled in every row of both files"""
    return [f for f in a[0] if re.search(r'(^|[_.\s-])(id|uuid|guid|key)$|[a-z]I[dD]$', f, 0 if re.search('[a-z]I[dD]$', f) else re.I)
            and all(r.get(f, '').strip() for x in (a, b) for r in x)]

def find_key(a, b):
    """A field that looks like an id and names every row in both files, or None"""
    for f in ids(a, b):
        if all(len({r[f] for r in x}) == len(x) for x in (a, b)):
            return f
    return None

def split(a, b):
    """No field names every row, but one may name most of them. -> (field, a, b without the repeated ones, [(row number, id) gone], [the same, changed]) or None"""
    many = {f: cc.Counter(r[f] for r in a) for f in ids(a, b)}
    key = max(many, key=lambda f: len(many[f]), default=None)
    if key is None or len(many[key]) * 2 < len(a):
        return None
    na, nb = many[key], cc.Counter(r[key] for r in b)
    twice = {k for n in (na, nb) for k in n if n[k] > 1}
    left = cc.Counter(json.dumps(r, sort_keys=True) for r in b if r[key] in twice)
    fewer, gone, changed = na - nb, [], []
    for n, r in enumerate(a, 1):
        if r[key] in twice:
            s = json.dumps(r, sort_keys=True)
            if left[s]:
                left[s] -= 1
            else:
                changed.append((n, r[key]))
    for x in reversed(changed[:]):              # as many as there are fewer now, the rest was changed
        if fewer[x[1]]:
            fewer[x[1]] -= 1
            changed.remove(x)
            gone.insert(0, x)
    return key, [r for r in a if r[key] not in twice], [r for r in b if r[key] not in twice], gone, changed

def short(x, n=30):
    return cc.label((x,)) if len(x) <= n else None

def differ(before, after, lost):
    """-> [what is gone, in words]. Puts the names of the rows that are gone in lost. Raises cc.Cannot."""
    a = cc.load(before)
    try:
        b = cc.load(after)
    except cc.Cannot as e:
        if str(e).endswith(': no rows') or not os.path.getsize(after):
            key = find_key(a, a)
            lost += [cc.label((r[key],)) if key else f'row {n}' for n, r in enumerate(a, 1)]
            return [f'all {len(a)} rows gone']
        raise
    total, key, twice, changed = len(a), find_key(a, b), [], []
    if not key:
        parts = split(a, b)
        if parts:
            key, a, b, twice, changed = parts
    pairs, gone, new, how, _ = cc.pair(a, b, [key] if key else [], (before, after))
    what, chars, where = cc.compare(pairs)
    out = []
    lost += gone + [cc.label((k,)) for _, k in twice]
    if gone or twice:
        s = f'{len(gone) + len(twice)} of {total} rows gone'
        if key:
            s += f' (by {key}, first: {", ".join(lost[:3])})'
            if twice:
                n, k = twice[0]
                s += f'; {len(twice)} of them shared their {key} with another row (first: {cc.label((k,))}, row {n} of the copy)'
        elif new:
            s += f' and {len(new)} new; a changed row counts as both, there is no id field'
        out.append(s)
    if changed:
        out.append(f'{len(changed)} rows that share their {key} with another row changed (first: {cc.label((changed[0][1],))}, row {changed[0][0]} of the copy)')
    rows = {n: (x, y) for n, x, y in pairs}
    for f in sorted(where, key=lambda f: -chars[f])[:5]:
        kinds = ', '.join(f'{k} in {n} rows' for k, n in what[f].items() if k != 'only added or moved')
        x, y = (r.get(f, '') for r in rows[where[f][0]])
        was = f', "{short(x)}" is now "{short(y)}"' if short(x) and short(y) else ''
        out.append(f'{f}: {kinds} (first: {where[f][0]}{was})')
    if len(where) > 5:
        out.append(f'and {len(where) - 5} more fields')
    return out

def longer(before, after):
    """-> [fields where a value got words and lost none, in words]. Nothing is gone, so the hook doesn't say it; --last and --session do."""
    a, b = cc.load(before), cc.load(after)
    key, at = find_key(a, b), {}
    if not key:
        parts = split(a, b)
        if parts:
            key, a, b = parts[:3]
    for n, x, y in cc.pair(a, b, [key] if key else [], (before, after))[0]:
        for f, old in x.items():
            new = y.get(f) or ''
            if old.strip() and len(new.split()) > len(old.split()) and not cc.words_gone(old, new):
                at.setdefault(f, []).append((n, old, new))
    out = []
    for f, rows in sorted(at.items(), key=lambda x: -len(x[1])):
        n, old, new = rows[0]
        out.append(f'{f}: words added and none gone in {len(rows)} rows (first: {n}' + (f', "{short(old)}" is now "{short(new)}"' if short(old) and short(new) else '') + ')')
    return out[:5] + ([f'and {len(out) - 5} more fields'] if len(out) > 5 else [])

def made_from(new, olds, lost):
    """new: a file that wasn't there at the start. olds: {name: copy}. -> (what it lacks, in words, the name of the old file) or None

    Only if exactly one file from the start has the same fields and at least half of the new rows come from it."""
    try:
        b = cc.load(new)
    except cc.Cannot:
        return None
    same = []
    for name, copy in olds.items():
        try:
            a = cc.load(copy)
        except cc.Cannot:
            continue
        if set(a[0]) == set(b[0]):
            same.append((name, a))
    if len(same) != 1:
        return None
    name, a = same[0]
    key = find_key(a, b)
    ra, rb = ([r[key] if key else json.dumps(r, sort_keys=True) for r in x] for x in (a, b))
    both = sum((cc.Counter(ra) & cc.Counter(rb)).values())
    if both * 2 < len(b) or both == len(a):
        return None
    left = cc.Counter(rb)
    for n, x in enumerate(ra, 1):
        if left[x]:
            left[x] -= 1
        else:
            lost.append(cc.label((x,)) if key else f'row {n}')
    return f"new, looks made from {name}: {len(a) - both} of its {len(a)} rows {'(by ' + key + ') ' if key else ''}aren't in here", name

def is_rows(p):
    """-> True, False, or None if the file can't be opened"""
    try:
        cc.load(p)
        return True
    except cc.Cannot:
        try:
            open(p, 'rb').close()
            return False
        except OSError:
            return None

def look(session):
    """-> (record, [(name, state, line, True for a loss, False for can't say, None for less in a new file, for the note)])"""
    d = folder(session)
    with open(os.path.join(d, 'record.json')) as f:
        rec = json.load(f)
    root, out = rec['root'], []
    names, _ = data_files(root)
    fresh = {}
    for n in names:
        if n not in rec['files'] and not any(n == x or x.endswith(os.sep) and (x == '.' + os.sep or n.startswith(x)) for x in rec['not_watched']):
            try:
                fresh[n] = digest(os.path.join(root, n))
            except OSError:
                pass
    for name, was in rec['files'].items():
        p, copy = os.path.join(root, name), os.path.join(d, was['copy'])
        try:
            now = stamp(p)
        except OSError as e:
            if was['sha'] in fresh.values() or is_rows(copy) is False:
                continue                        # moved, or never a list of rows
            if there(p) is None or is_rows(copy) is None:
                why = f"I can't look at it now ({e.strerror})" if there(p) is None else "the file is gone, and I can't open its copy, so I don't know if it had rows"
                out.append((name, 'locked', f'{name}: {why}. Copy: {copy}{receipt(d, was["sha"])}', False, None))
                continue
            out.append((name, 'no file', f'{name}: the file is gone. Copy: {copy}{receipt(d, was["sha"])}', True, {'before': was['sha'], 'after': None, 'gone': []}))
            continue
        if untouched(now, was['stamp']):
            continue
        try:
            sha = digest(p)
            if sha == was['sha']:
                continue
            lost = []
            gone = differ(copy, p, lost)
        except (cc.Cannot, OSError) as e:
            if is_rows(copy) is not False:
                out.append((name, str(now), f"{name}: changed, and I can't compare it ({str(e).replace(p, 'now').replace(copy, 'before')}). Copy: {copy}{receipt(d, was['sha'])}", False, None))
            continue
        if gone:
            out.append((name, sha, f"{name}: {'; '.join(gone)}. Copy: {copy}{receipt(d, was['sha'])}", True, {'before': was['sha'], 'after': sha, 'gone': lost}))
    olds = {n: os.path.join(d, w['copy']) for n, w in rec['files'].items()}
    for n, sha in fresh.items():
        if sha in (w['sha'] for w in rec['files'].values()):
            continue
        if rec['new'].get(n, [''])[0] != sha:
            lost = []
            words, old = made_from(os.path.join(root, n), olds, lost) or (None, None)
            rec['new'][n] = [sha, words, old and {'before': rec['files'][old]['sha'], 'after': sha, 'gone': lost}]
        if rec['new'][n][1]:
            out.append((n, sha, f'{n}: {rec["new"][n][1]}', None, (rec['new'][n] + [None])[2]))
    return rec, out

def hook(e):
    """-> (what to say, or None, what to do once it is said, or None). It remembers a loss as told only after that, so a message that got lost comes again"""
    session, event = str(e.get('session_id') or ''), e.get('hook_event_name')
    if not session:
        return None, None
    if event == 'SessionStart':
        return start(session, os.path.abspath(e.get('cwd') or '.'))
    if event != 'Stop':
        return None, None
    try:
        rec, found = look(session)
    except FileNotFoundError:
        return "cutwatch: no copies from the start of this session, so I can't say what is gone", None
    keep = since_last(session, rec['root'], [n for n in data_files(rec['root'])[0] if n not in rec['not_watched']])[1]
    news = [x for x in found if [x[0], x[1]] not in rec['told']]
    rec['told'] += [[x[0], x[1]] for x in news]
    say = [rec.pop('untold', '')]               # the message at the start didn't get out
    if news:
        say.append('since this session started:\n' + '\n'.join('- ' + x[2] for x in news) + note(session, rec['root'], news))
    def told():
        save(folder(session), rec)
        keep()
    return 'cutwatch, ' + '\n'.join(filter(None, say)) if any(say) else None, told

def tell(say):
    print(json.dumps({'systemMessage': say}))
    sys.stdout.flush()

def main(argv):
    if not argv:
        try:
            say, told = hook(json.load(sys.stdin))
        except Exception as e:                  # never stand in the way of a session, but don't be quiet either
            say, told = f'cutwatch failed: {type(e).__name__}: {e}', None
        try:
            if say:
                tell(say)
        except OSError as e:                    # nobody got it, so don't remember it as told
            os.dup2(os.open(os.devnull, os.O_WRONLY), 1)        # or Python tries to write it again when it ends
            print(f"cutwatch: I couldn't deliver this ({e.strerror}): {say}", file=sys.stderr)
            return 1
        try:
            if told:
                told()
        except Exception as e:                  # then the same message comes again next time
            if not say:
                tell(f'cutwatch failed: {type(e).__name__}: {e}')
        return 0
    if argv == ['--last']:
        try:
            all_ = [x for x in os.listdir(STORE) if os.path.isfile(os.path.join(STORE, x, 'record.json'))]
            session = max(all_, key=lambda x: os.path.getmtime(os.path.join(STORE, x, 'files')), default='')
            since = os.path.getmtime(os.path.join(STORE, session, 'files')) if session else 0
            for x in os.listdir(STORE):         # a session I can't read may be the newest
                if there(os.path.join(STORE, x, 'record.json')) is None and os.path.getmtime(os.path.join(STORE, x)) >= since:
                    print(f"I can't open the copies of session {x}, and it may be the newest")
                    return 22
            if not session:
                raise ValueError
        except (OSError, ValueError):
            print('no session recorded')
            return 22
    elif len(argv) == 2 and argv[0] == '--about':
        try:
            notes, bad = about(argv[1])
        except OSError as e:
            print(e, file=sys.stderr)
            return 2
        for x, was in notes:
            print(f"- {x['at']}, session {x['session']}: {x['says']}")
            if x['gone']:
                print(f"  gone: {', '.join(x['gone'])}" + (f" and {x['n'] - len(x['gone'])} more" if x['n'] > len(x['gone']) else ''))
            for y, rows in was:
                print(f"  gone at {y['at']}, back in this version: {', '.join(rows)}")
            if was:
                print('  (back: the name is there again. I compare names here, so the values can differ)')
        if bad:
            print(f"I can't read {bad} line{'s' * (bad != 1)} of gone.jsonl, so a loss may be missing here")
        print('GONE' if notes else 'no note on this exact version. That is not the same as nothing gone.')
        return 20 if notes else 22
    elif len(argv) == 2 and argv[0] == '--session':
        session = argv[1]
    else:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        rec, found = look(session)
    except FileNotFoundError:
        print(f'no copies for session {session}')
        return 22
    except (OSError, ValueError) as e:
        print(f"I can't read the record of session {session}: {e}")
        return 22
    try:
        when = time.strftime('%Y-%m-%d %H:%M', time.localtime(os.path.getmtime(os.path.join(folder(session), 'files'))))
    except OSError:
        when = "I can't tell when"
    print(f"{rec['root']}: {len(rec['files'])} files copied at the start of {session}, {when}")
    still, put_right = lost_before(rec)
    if still:
        print('Compared with how it was before this session:\n' + '\n'.join('- ' + x for x in still) + '\nSince this session started:' * bool(found))
    for x in found:
        print('- ' + x[2])
    for name, was in rec['files'].items():
        p = os.path.join(rec['root'], name)
        try:
            more = [] if untouched(stamp(p), was['stamp']) else longer(os.path.join(folder(session), was['copy']), p)
        except (cc.Cannot, OSError):
            continue                            # look has said so, if it was a list of rows
        if more:
            print(f"  not a loss, {name}: {'; '.join(more)}")
    whole = {os.path.join(rec['root'], n) for n in rec['files']} - {os.path.join(rec['root'], x[0]) for x in found}
    started = {x['sha'] for x in rec['files'].values()}
    for x in put_right:
        print(f'  gone when this session started, not so now: {x}')
    try:
        notes, bad = notes_kept()
        for n in notes:
            if n['session'] == session and n['file'] in whole and n['before'] in started:      # the others are from before the start
                print(f"  seen at {n['at']}, not so now: {n['says']}")
    except OSError:
        bad = 1
    if bad:
        print("  I can't read all of gone.jsonl, so a loss that was put right may be missing here")
    if rec['not_watched']:
        print(f"NOT watched: {listed(rec['not_watched'])}")
    if still or any(x[3] for x in found):
        print('GONE')
        return 20
    if found and all(x[3] is None for x in found) and not rec['not_watched']:
        print('LESS in a new file, nothing gone from the old ones')
        return 21
    if found or rec['not_watched']:
        print("CAN'T SAY for all of it")
        return 22
    if not rec['files']:
        print(f"NOTHING TO COMPARE: no {', '.join(KINDS)} file was there when the session started")
        return 22
    print('nothing gone')
    return 0

if __name__ == '__main__':
    for s in (sys.stdin, sys.stdout, sys.stderr):      # Windows has another default, Claude Code writes UTF-8
        s.reconfigure(encoding='utf-8', errors='surrogateescape' if s is sys.stdin else 'backslashreplace')      # half a character can't be printed
    sys.exit(main(sys.argv[1:]))
