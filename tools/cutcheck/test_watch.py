"""python3 test_watch.py: cases for cutwatch.py, then the same cases against copies broken on purpose."""
import csv, glob, hashlib, json, os, subprocess, sys, tempfile, shutil, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = [{'id': f'p{i}', 'seq': 'MKV' * 5 + str(i), 'note': 'as measured'} for i in range(20)]
PLAIN = [{'q': f'question {i}', 'a': f'answer {i}'} for i in range(20)]

def jl(p, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        f.writelines(json.dumps(r) + '\n' for r in rows)

def table(p, rows):
    with open(p, 'w', newline='') as f:
        w = csv.DictWriter(f, rows[0]); w.writeheader(); w.writerows(rows)

class Session:
    def __init__(s, tool, d, env):
        s.tool, s.d, s.w = tool, d, os.path.join(d, 'work')
        s.env = {**os.environ, 'CUTWATCH_DIR': os.path.join(d, 'store'), 'PYTHONDONTWRITEBYTECODE': '1', **env}
        os.mkdir(s.w)
        jl(s.w + '/raw.jsonl', ROWS); table(s.w + '/t.csv', PLAIN); jl(s.w + '/sub/deep.jsonl', ROWS[:5])
        json.dump({'name': 'x'}, open(s.w + '/package.json', 'w'))
    def ev(s, name, sid='s1'):
        r = subprocess.run([sys.executable, s.tool], input=json.dumps({'session_id': sid, 'hook_event_name': name, 'cwd': s.w}), capture_output=True, text=True, env=s.env, cwd=s.w)
        assert r.returncode == 0, r.stderr
        return json.loads(r.stdout)['systemMessage'] if r.stdout.strip() else ''
    def lost(s, name, sid='s1'):
        """the same, and nobody gets what it says"""
        with open('/dev/full', 'w') as full:
            r = subprocess.run([sys.executable, s.tool], input=json.dumps({'session_id': sid, 'hook_event_name': name, 'cwd': s.w}), stdout=full, stderr=subprocess.PIPE, text=True, env=s.env, cwd=s.w)
        return r.returncode, r.stderr
    def ask(s, *a):
        r = subprocess.run([sys.executable, s.tool, *(a or ('--session', 's1'))], capture_output=True, text=True, env=s.env, cwd=s.w)
        return r.returncode, r.stdout

CASES = {}
def case(*, env={}):
    def put(f):
        CASES[f.__name__] = (f, env); return f
    return put

@case()
def nothing_happened(s): return s.ev('Stop') == '' and s.ask()[0] == 0
@case()
def start_says_what_it_copied(s): return 'copied 4 data files' in s.first
@case()
def rows_dropped(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); m = s.ev('Stop')
    return 'raw.jsonl: 3 of 20 rows gone (by id, first: p0, p1, p2)' in m and s.ask()[0] == 20
@case()
def said_once(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); return bool(s.ev('Stop')) and s.ev('Stop') == '' and s.ask()[0] == 20
@case()
def said_again_when_more_goes(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[6:]); return '6 of 20' in s.ev('Stop')
@case()
def words_replaced(s):
    jl(s.w + '/raw.jsonl', [{**r, 'seq': 'removed'} for r in ROWS]); return 'seq: text gone in 20 rows' in s.ev('Stop')
@case()
def field_dropped(s):
    jl(s.w + '/raw.jsonl', [{'id': r['id'], 'seq': r['seq']} for r in ROWS]); return 'note: field gone in 20 rows' in s.ev('Stop')
@case()
def rows_added_is_quiet(s):
    jl(s.w + '/raw.jsonl', ROWS + [{'id': 'p99', 'seq': 'A', 'note': 'b'}]); return s.ev('Stop') == '' and s.ask()[0] == 0
@case()
def example_of_a_change(s):
    jl(s.w + '/raw.jsonl', [{**r, 'note': 'guessed'} if r['id'] in ('p4', 'p9') else r for r in ROWS])
    return 'note: text gone in 2 rows (first: p4, "as measured" is now "guessed")' in s.ev('Stop')
@case()
def long_text_is_not_shown(s):
    jl(s.w + '/raw.jsonl', [{**r, 'seq': 'x' * 40} for r in ROWS]); return 'seq: text gone in 20 rows (first: p0)' in s.ev('Stop')
TWICE = ROWS + [{**ROWS[5], 'note': 'second value'}, ROWS[7]]
@case()
def shared_id_one_goes(s):
    jl(s.w + '/raw.jsonl', TWICE); s.ev('SessionStart', 's3'); jl(s.w + '/raw.jsonl', ROWS); m = s.ev('Stop', 's3')
    return '2 of 22 rows gone (by id, first: p5, p7); 2 of them shared their id with another row (first: p5, row 21 of the copy)' in m
@case()
def shared_id_beside_a_change(s):
    jl(s.w + '/raw.jsonl', TWICE); s.ev('SessionStart', 's3'); jl(s.w + '/raw.jsonl', [{**r, 'note': 'guessed'} if r['id'] == 'p4' else r for r in TWICE[1:-1]]); m = s.ev('Stop', 's3')
    return '2 of 22 rows gone (by id, first: p0, p7); 1 of them' in m and 'note: text gone in 1 rows (first: p4' in m
@case()
def shared_id_changed(s):
    jl(s.w + '/raw.jsonl', TWICE); s.ev('SessionStart', 's3'); jl(s.w + '/raw.jsonl', TWICE[:20] + [{**TWICE[20], 'note': 'third'}, TWICE[21]]); m = s.ev('Stop', 's3')
    return 'rows gone' not in m and '1 rows that share their id with another row changed (first: p5, row 21 of the copy)' in m
@case()
def user_id_is_no_row_id(s):
    r = [{'user_id': f'u{i % 3}', 'n': str(i)} for i in range(20)]
    jl(s.w + '/raw.jsonl', r); s.ev('SessionStart', 's3'); jl(s.w + '/raw.jsonl', r[2:]); m = s.ev('Stop', 's3')
    return '2 of 20 rows gone' in m and 'by user_id' not in m
@case()
def reordered_is_quiet(s):
    jl(s.w + '/raw.jsonl', ROWS[::-1]); table(s.w + '/t.csv', PLAIN[::-1]); return s.ev('Stop') == ''
@case()
def no_id_field(s):
    table(s.w + '/t.csv', PLAIN[:-2]); return 't.csv: 2 of 20 rows gone' in s.ev('Stop')
@case()
def file_deleted(s):
    os.remove(s.w + '/raw.jsonl'); return 'raw.jsonl: the file is gone' in s.ev('Stop') and s.ask()[0] == 20
@case()
def file_moved_is_quiet(s):
    os.rename(s.w + '/raw.jsonl', s.w + '/sub/raw2.jsonl'); return s.ev('Stop') == ''
@case()
def subfolder(s):
    jl(s.w + '/sub/deep.jsonl', ROWS[:4]); return 'deep.jsonl: 1 of 5 rows gone' in s.ev('Stop')
@case()
def copy_can_be_put_back(s):
    old = open(s.w + '/raw.jsonl').read(); jl(s.w + '/raw.jsonl', ROWS[3:]); m = s.ev('Stop')
    return open(m.split('Copy: ')[1].split('\n')[0]).read() == old
@case()
def copy_has_a_receipt(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); m = s.ev('Stop')
    sha = hashlib.sha256(open(m.split('Copy: ')[1].split('\n')[0], 'rb').read()).hexdigest()
    return f'sha256 of the copy: {sha[:16]}, made ' in m
@case()
def receipt_is_from_the_start(s):
    old = hashlib.sha256(open(s.w + '/raw.jsonl', 'rb').read()).hexdigest(); os.remove(s.w + '/raw.jsonl')
    p = s.ev('Stop').split('Copy: ')[1].split('\n')[0]; open(p, 'a').write('{"id": "late"}\n')
    return f'sha256 of the copy: {old[:16]}, made ' in s.ask()[1]
@case(env={'CUTWATCH_DAYS': '3'})
def receipt_has_the_day(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); r = glob.glob(s.d + '/store/*/record.json')[0]; os.utime(r, (1e9, 1e9))
    return 'kept at least until 2001-09-12' in s.ask()[1]
@case()
def receipt_has_the_day_it_was_made(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); f = glob.glob(s.d + '/store/*/files')[0]; os.utime(f, (1e9, 1e9))
    m = s.ev('Stop'); return 'made 2001-09-09, kept at least until 2' in m and 'until 2001' not in m
@case()
def receipt_between_sessions(s):
    s.ev('Stop'); old = hashlib.sha256(open(s.w + '/raw.jsonl', 'rb').read()).hexdigest()
    jl(s.w + '/raw.jsonl', ROWS[3:]); return f'sha256 of the copy: {old[:16]}, made ' in s.ev('SessionStart', 's2')
@case()
def second_start_keeps_the_first_copies(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('SessionStart'); return '3 of 20' in s.ev('Stop')
@case()
def broken_file(s):
    open(s.w + '/raw.jsonl', 'w').write('{not json\n'); m = s.ev('Stop'); return "I can't compare it" in m and 'kept at least until' in m and s.ask()[0] == 22
@case()
def emptied(s):
    open(s.w + '/raw.jsonl', 'w').write('\n'); open(s.w + '/t.csv', 'w').close(); m = s.ev('Stop')
    return 'raw.jsonl: all 20 rows gone' in m and 't.csv: all 20 rows gone' in m and s.ask()[0] == 20
@case()
def config_change_is_quiet(s):
    json.dump({'name': 'y'}, open(s.w + '/package.json', 'w')); return s.ev('Stop') == ''
@case()
def cleaned_copy(s):
    jl(s.w + '/clean.jsonl', ROWS[4:]); os.remove(s.w + '/sub/deep.jsonl'); s2 = s.ev('Stop')
    return 'clean.jsonl: new' not in s2                 # two files with the same fields: it can't tell which, so it doesn't guess
@case()
def cleaned_copy_one_source(s):
    table(s.w + '/clean.csv', PLAIN[4:]); m = s.ev('Stop')
    return "clean.csv: new, looks made from t.csv: 4 of its 20 rows aren't in here" in m and s.ask()[0] == 21 and s.ev('Stop') == ''
@case()
def other_new_file_is_quiet(s):
    table(s.w + '/n.csv', [{'q': 'else', 'a': 'other'}]); table(s.w + '/full.csv', PLAIN[::-1]); return s.ev('Stop') == ''
@case(env={'CUTWATCH_FILE_MB': '0.001'})
def too_big_is_named(s): return 'NOT watched' in s.first and 'raw.jsonl' in s.first and s.ask()[0] == 22
@case()
def no_start(s): return 'no copies' in s.ev('Stop', 'other') and s.ask('--session', 'other')[0] == 22
@case()
def last(s): return s.ask('--last')[0] == 0 and s.ask('--bogus')[0] == 2
@case()
def last_says_when(s):
    os.utime(os.path.join(s.d, 'store', 's1', 'files'), (time.time() - 30 * 86400,) * 2); code, out = s.ask('--last')
    return code == 0 and time.strftime('%Y-%m-%d', time.localtime(time.time() - 30 * 86400)) in out.split('\n')[0]
@case()
def old_copies_go(s):
    r = s.d + '/store/s1/record.json'; os.utime(r, (time.time() - 8 * 86400,) * 2); s.ev('SessionStart', 's2')
    return not os.path.exists(s.d + '/store/s1') and os.path.exists(s.d + '/store/s2')
@case()
def half_made_copies_go_too(s):
    d = s.d + '/store/s1'; os.remove(d + '/record.json'); os.utime(d, (time.time() - 8 * 86400,) * 2); s.ev('SessionStart', 's2')
    return not os.path.exists(d) and os.path.exists(s.d + '/store/s2')
@case()
def cwd_moves(s):
    jl(s.w + '/raw.jsonl', ROWS[1:]); w, s.w = s.w, s.w + '/sub'; m = s.ev('Stop'); s.w = w; return '1 of 20' in m

@case()
def note_outlives_the_copies(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); os.utime(s.d + '/store/s1/record.json', (time.time() - 8 * 86400,) * 2); s.ev('SessionStart', 's2')
    os.rename(s.w + '/raw.jsonl', s.w + '/final.jsonl'); c, out = s.ask('--about', s.w + '/final.jsonl')
    return not os.path.exists(s.d + '/store/s1') and c == 20 and 'session s1' in out and 'gone: p0, p1, p2\n' in out
@case()
def note_goes_back_through_two_sessions(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); s.ev('SessionStart', 's2'); jl(s.w + '/raw.jsonl', ROWS[3:-1]); s.ev('Stop', 's2')
    out = s.ask('--about', s.w + '/raw.jsonl')[1]; return 'gone: p19\n' in out and 'gone: p0, p1, p2\n' in out and out.index('p19') < out.index('p0, p1')
@case()
def note_is_for_that_version_only(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[4:]); c, out = s.ask('--about', s.w + '/raw.jsonl')
    return c == 22 and 'not the same as nothing gone' in out and s.ask('--about', s.w + '/nowhere')[0] == 2
@case()
def note_on_a_cleaned_copy(s):
    table(s.w + '/clean.csv', PLAIN[4:]); s.ev('Stop'); c, out = s.ask('--about', s.w + '/clean.csv')
    return c == 20 and 'gone: row 1, row 2, row 3, row 4\n' in out
@case()
def note_has_no_contents(s):
    jl(s.w + '/raw.jsonl', [{**r, 'seq': 'x' * 40} for r in ROWS[3:]]); s.ev('Stop'); return 'MKV' not in open(s.d + '/store/gone.jsonl').read()
@case()
def only_you_can_open_the_notes(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); return os.stat(s.d + '/store/gone.jsonl').st_mode & 0o77 == 0
@case()
def only_you_can_open_the_store(s): return os.stat(s.d + '/store/s1').st_mode & 0o77 == 0
@case()
def note_when_emptied(s):
    open(s.w + '/raw.jsonl', 'w').close(); s.ev('Stop'); return 'p0, p1' in s.ask('--about', s.w + '/raw.jsonl')[1]
@case()
def two_files_end_the_same(s):
    for n in ('/raw.jsonl', '/t.csv'): open(s.w + n, 'w').close()
    s.ev('Stop'); out = s.ask('--about', s.w + '/raw.jsonl')[1]; return 'raw.jsonl: all 20' in out and 't.csv: all 20' in out
@case()
def gone_then_back_then_others(s):
    jl(s.w + '/raw.jsonl', ROWS[:-3]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[2:]); s.ev('Stop')
    out = s.ask('--about', s.w + '/raw.jsonl')[1]; return 'gone: p0, p1\n' in out and 'back in this version: p17, p18, p19\n' in out
@case()
def back_with_other_values_says_so(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); jl(s.w + '/raw.jsonl', [{**r, 'note': 'x'} if i < 3 else r for i, r in enumerate(ROWS)]); s.ev('Stop')
    out = s.ask('--about', s.w + '/raw.jsonl')[1]; return 'back in this version: p0, p1, p2\n' in out and 'the values can differ' in out
@case()
def gone_and_restored_when_asked(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS); a = s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[:5]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS)
    code, out = s.ask(); return a == '' and code == 0 and out.count('not so now: raw.jsonl: ') == 2 and '3 of 20 rows gone' in out and '15 of 20 rows gone' in out and out.endswith('nothing gone\n')
@case()
def still_gone_is_not_called_restored(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[2:]); s.ev('Stop'); return 'not so now' not in s.ask()[1]
@case()
def half_a_line_in_the_notes(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); open(s.d + '/store/gone.jsonl', 'a').write('{"at": "20'); code, out = s.ask()
    return code == 20 and "can't read all of gone.jsonl" in out and out.endswith('GONE\n')
@case()
def restored_in_another_session(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS); s.ev('SessionStart', 's2'); return 'not so now' not in s.ask('--session', 's2')[1]
@case()
def gone_and_then_more_is_not_back(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[6:]); s.ev('Stop'); return 'back' not in s.ask('--about', s.w + '/raw.jsonl')[1]
@case()
def gone_later_is_not_back(s):
    jl(s.w + '/raw.jsonl', ROWS[2:]); s.ev('Stop'); shutil.copy(s.w + '/raw.jsonl', s.d + '/old.jsonl'); jl(s.w + '/raw.jsonl', ROWS[:-3]); s.ev('Stop')
    return 'back' not in s.ask('--about', s.d + '/old.jsonl')[1]

@case()
def cut_between_sessions(s):
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); m = s.ev('SessionStart', 's2')
    return 'raw.jsonl: 3 of 20 rows gone (by id, first: p0, p1, p2), since 2' in m and (s.d + '/store/s1/files/').replace('\\', '/') in m.replace('\\', '/') and s.ev('Stop', 's2') == '' and 'raw' not in s.ev('SessionStart', 's3')
@case()
def cut_between_sessions_after_a_change(s):
    jl(s.w + '/raw.jsonl', ROWS + [{'id': 'p99', 'seq': 'A', 'note': 'b'}]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS); m = s.ev('SessionStart', 's2')
    return '1 of 21 rows gone (by id, first: p99)' in m and 'Copy' not in m
@case()
def cut_and_never_stopped(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); return '3 of 20' in s.ev('SessionStart', 's2')
@case()
def told_at_stop_is_not_told_again(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('Stop'); return 'Before' not in s.ev('SessionStart', 's2')
@case()
def between_sessions_without_ids(s):
    table(s.w + '/t.csv', PLAIN[4:]); return 't.csv: 20 rows then, 16 now' in s.ev('SessionStart', 's2')
@case()
def between_sessions_swapped_rows(s):
    jl(s.w + '/raw.jsonl', ROWS[1:] + [{'id': 'p99', 'seq': 'A', 'note': 'b'}]); return '1 of 20 rows gone (by id, first: p0)' in s.ev('SessionStart', 's2')
@case()
def between_sessions_emptied_and_deleted(s):
    open(s.w + '/raw.jsonl', 'w').close(); os.remove(s.w + '/t.csv'); os.remove(s.w + '/package.json'); m = s.ev('SessionStart', 's2')
    return 'raw.jsonl: 20 rows then, 0 now' in m and 't.csv: the file is gone, it had 20 rows' in m and 'package' not in m
@case()
def between_sessions_all_deleted(s):
    shutil.rmtree(s.w); os.mkdir(s.w); return 'raw.jsonl: the file is gone' in s.ev('SessionStart', 's2')
@case()
def between_sessions_unreadable(s):
    open(s.w + '/raw.jsonl', 'a').write('{"id"'); return "raw.jsonl: had 20 rows, and I can't read it now" in s.ev('SessionStart', 's2')
@case()
def between_sessions_quiet(s):
    """renamed, another order, a new row, other words, one more word"""
    os.rename(s.w + '/t.csv', s.w + '/u.csv'); jl(s.w + '/raw.jsonl', [{**r, 'note': 'x y' + ' z' * (r['id'] == 'p3')} for r in ROWS[::-1]] + [{'id': 'p99', 'seq': 'A', 'note': 'b'}]); os.utime(s.w + '/sub/deep.jsonl', (1, 1))
    return 'Before' not in s.ev('SessionStart', 's2')
@case()
def about_goes_back_between_sessions(s):
    jl(s.w + '/raw.jsonl', ROWS[1:]); s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('SessionStart', 's2'); jl(s.w + '/raw.jsonl', ROWS[3:-1]); s.ev('Stop', 's2')
    out = s.ask('--about', s.w + '/raw.jsonl')[1]; return [x for x in out.split('\n') if 'gone: ' in x] == ['  gone: p19', '  gone: p1, p2', '  gone: p0']
@case()
def a_new_file_is_remembered(s):
    jl(s.w + '/new.jsonl', [{'k': str(i)} for i in range(9)]); s.ev('Stop'); jl(s.w + '/new.jsonl', [{'k': '1'}]); return 'new.jsonl: 9 rows then, 1 now' in s.ev('SessionStart', 's2')
@case()
def what_it_remembers_has_no_contents(s):
    x = glob.glob(s.d + '/store/last-*'); return len(x) == 1 and 'MKV' not in open(x[0]).read()
@case()
def only_you_can_open_what_it_remembers(s):
    x = glob.glob(s.d + '/store/last-*'); return len(x) == 1 and os.stat(x[0]).st_mode & 0o77 == 0
@case()
def remembered_after_the_copies_go(s):
    s.ev('Stop'); shutil.rmtree(s.d + '/store/s1'); jl(s.w + '/raw.jsonl', ROWS[3:]); m = s.ev('SessionStart', 's2'); return '3 of 20' in m and 'Copy' not in m
@case()
def between_sessions_id_field_gone(s):
    jl(s.w + '/raw.jsonl', [{'seq': r['seq']} for r in ROWS[2:]]); return 'raw.jsonl: 20 rows then, 18 now' in s.ev('SessionStart', 's2')
@case()
def too_big_for_a_while_is_still_remembered(s):
    jl(s.w + '/raw.jsonl', ROWS * 9); s.env['CUTWATCH_FILE_MB'] = '0.002'; a = s.ev('SessionStart', 's2'); jl(s.w + '/raw.jsonl', ROWS[3:])
    s.env['CUTWATCH_FILE_MB'] = '1'; return 'NOT watched' in a and 'raw.jsonl: 3 of 20' in s.ev('SessionStart', 's3')
@case()
def between_sessions_shared_id(s):
    p = s.w + '/raw.jsonl'; jl(p, ROWS + ROWS[5:6]); s.ev('Stop'); jl(p, ROWS[1:]); m = s.ev('SessionStart', 's2'); return 'raw.jsonl: 2 of 21 rows gone (by id, first: p0, p5)' in m
@case()
def between_sessions_shared_id_quiet(s):
    p = s.w + '/raw.jsonl'; jl(p, ROWS + ROWS[5:6]); s.ev('Stop'); jl(p, (ROWS + ROWS[5:6] + ROWS[5:6])[::-1]); return 'Before' not in s.ev('SessionStart', 's2')
@case()
def between_sessions_user_id_is_no_row_id(s):
    p = s.w + '/raw.jsonl'; jl(p, [{'user_id': str(i % 5), 'q': str(i)} for i in range(20)]); s.ev('Stop'); jl(p, [{'user_id': str(i % 5), 'q': str(i)} for i in range(17)])
    return 'raw.jsonl: 20 rows then, 17 now' in s.ev('SessionStart', 's2')
@case()
def between_sessions_row_swapped_without_ids(s):
    table(s.w + '/t.csv', PLAIN[:6] + [{'q': 'else', 'a': 'other'}] + PLAIN[7:]); m = s.ev('SessionStart', 's2')
    return 't.csv: 20 rows then, 20 now; 1 of the old ones gone or changed (no id to go by, first: row 7), since 2' in m and 'Before' not in s.ev('SessionStart', 's3')
@case()
def between_sessions_only_gone_without_ids(s):
    table(s.w + '/t.csv', PLAIN[4:]); return '20 rows then, 16 now; 4 of the old ones gone (no id to go by, first: row 1, row 2, row 3), since' in s.ev('SessionStart', 's2')
@case()
def between_sessions_more_rows_and_one_gone(s):
    table(s.w + '/t.csv', PLAIN[1:] + [{'q': str(i), 'a': 'new'} for i in range(5)]); return '20 rows then, 24 now; 1 of the old ones gone or changed (no id to go by, first: row 1)' in s.ev('SessionStart', 's2')
@case()
def between_sessions_quiet_without_ids(s):
    """another order, a new column, a new row"""
    table(s.w + '/t.csv', [{'n': str(i), **r} for i, r in enumerate(PLAIN[::-1] + [{'q': 'new', 'a': 'new'}])]); return 'Before' not in s.ev('SessionStart', 's2')
@case()
def between_sessions_the_same_row_twice(s):
    p = s.w + '/t.csv'; table(p, PLAIN + PLAIN[2:3]); s.ev('Stop'); table(p, PLAIN); return '21 rows then, 20 now; 1 of the old ones gone (no id to go by, first: row 21)' in s.ev('SessionStart', 's2')
@case()
def between_sessions_every_row_changed(s):
    table(s.w + '/t.csv', [{**r, 'a': 'x'} for r in PLAIN]); return '20 rows then, 20 now; 20 of the old ones gone or changed (no' in s.ev('SessionStart', 's2')
@case()
def between_sessions_fewer_words(s):
    jl(s.w + '/raw.jsonl', [{**r, 'note': ''} if r['id'] in ('p4', 'p9') else r for r in ROWS]); m = s.ev('SessionStart', 's2')
    return 'raw.jsonl: 2 rows have fewer words than before (first: p4, 4 then, 2 now), since 2' in m and 'rows gone' not in m and 'Before' not in s.ev('SessionStart', 's3')
@case()
def between_sessions_row_gone_and_fewer_words(s):
    jl(s.w + '/raw.jsonl', [{**ROWS[1], 'note': 'measured'}] + ROWS[2:]); return '1 of 20 rows gone (by id, first: p0); 1 row has fewer words than before (first: p1, 4 then, 3 now), since' in s.ev('SessionStart', 's2')
@case()
def between_sessions_words_lost_in_a_new_column(s):
    """a new column doesn't make up for what went"""
    jl(s.w + '/raw.jsonl', [{'id': r['id'], 'seq': r['seq'], 'why': 'a b c'} for r in ROWS]); return '20 rows have fewer words than before (first: p0, 4 then, 2 now)' in s.ev('SessionStart', 's2')
@case()
def between_sessions_fewer_words_shared_id_quiet(s):
    """which of the two was it? It can't tell, so it says nothing"""
    p = s.w + '/raw.jsonl'; jl(p, ROWS + ROWS[5:6]); s.ev('Stop'); jl(p, ROWS + [{**ROWS[5], 'note': ''}]); return 'Before' not in s.ev('SessionStart', 's2')
@case()
def between_sessions_fewer_words_put_back(s):
    jl(s.w + '/raw.jsonl', [{**ROWS[0], 'note': ''}] + ROWS[1:]); s.ev('SessionStart', 's2'); a = s.ask('--session', 's2'); jl(s.w + '/raw.jsonl', ROWS); b = s.ask('--session', 's2')
    return a[0] == 20 and '1 row has fewer words' in a[1] and b[0] == 0
@case()
def between_sessions_remembered_by_an_older_one(s):
    """no word counts in it: quiet about them, and written at the next look"""
    f, = glob.glob(s.d + '/store/last-*'); x = json.load(open(f))
    for v in x['files'].values(): del v['words']
    json.dump(x, open(f, 'w')); s.ev('Stop'); y = json.load(open(f))['files']['raw.jsonl']['words']
    json.dump(x, open(f, 'w')); jl(s.w + '/raw.jsonl', [{**r, 'note': ''} for r in ROWS]); return y == [4] * 20 and 'Before' not in s.ev('SessionStart', 's2')
@case()
def about_names_rows_without_ids(s):
    table(s.w + '/t.csv', PLAIN[:3] + PLAIN[5:]); s.ev('SessionStart', 's2'); a = s.ask('--about', s.w + '/t.csv')[1]
    open(s.w + '/t.csv', 'w').close(); s.ev('SessionStart', 's3'); b = s.ask('--about', s.w + '/t.csv')[1]
    return '  gone: row 4, row 5\n' in a and '18 rows then, 0 now, since' in b and '  gone: row 1, row 2, row 3, row 4' in b
@case()
def remembered_by_an_older_cutwatch(s):
    f = s.d + '/store/' + [n for n in os.listdir(s.d + '/store') if n.startswith('last-')][0]; x = json.load(open(f))
    for v in x['files'].values(): del v['fields'], v['sums'], v['words']
    json.dump(x, open(f, 'w')); table(s.w + '/t.csv', PLAIN[1:]); a = s.ev('SessionStart', 's2'); b = 'sums' in json.load(open(f))['files']['raw.jsonl']
    return 't.csv: 20 rows then, 19 now, since' in a and b
@case()
def last_after_a_loss_before_the_session(s):
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('SessionStart', 's2'); a = s.ev('Stop', 's2'); code, out = s.ask('--last')
    return a == '' and code == 20 and out.count('3 of 20 rows gone (by id, first: p0, p1, p2), since ') == 1 and 'not so now' not in out and out.endswith('GONE\n')
@case()
def last_after_a_loss_before_the_session_without_ids(s):
    s.ev('Stop'); table(s.w + '/t.csv', PLAIN[:4] + PLAIN[5:]); s.ev('SessionStart', 's2'); code, out = s.ask('--last')
    return code == 20 and '1 of the old ones gone (no id to go by, first: row 5)' in out and 'nothing gone' not in out
@case()
def last_after_it_was_put_right(s):
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('SessionStart', 's2'); jl(s.w + '/raw.jsonl', ROWS[::-1]); s.ev('Stop', 's2'); code, out = s.ask('--last')
    return code == 0 and out.count('not so now: raw.jsonl: 3 of 20 rows gone') == 1 and out.endswith('nothing gone\n')
@case()
def last_after_some_came_back(s):
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('SessionStart', 's2'); jl(s.w + '/raw.jsonl', ROWS[1:]); code, out = s.ask('--last')
    return code == 20 and 'raw.jsonl: 1 of 20 rows gone (by id, first: p0), since ' in out
@case()
def last_after_a_file_went_before_the_session(s):
    s.ev('Stop'); os.remove(s.w + '/raw.jsonl'); s.ev('SessionStart', 's2'); a = s.ask('--last'); jl(s.w + '/raw.jsonl', ROWS); b = s.ask('--last')
    return a[0] == 20 and 'raw.jsonl: the file is gone, it had 20 rows, since ' in a[1] and b[0] == 0 and 'not so now: raw.jsonl: the file is gone' in b[1]
@case()
def last_tells_it_for_that_session_only(s):
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('SessionStart', 's2'); s.ev('Stop', 's2'); s.ev('SessionStart', 's3')
    return s.ask('--session', 's3')[0] == 0 and s.ask('--session', 's2')[0] == 20
@case()
def last_after_a_loss_before_and_in_the_session(s):
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); s.ev('SessionStart', 's2'); jl(s.w + '/raw.jsonl', ROWS[5:]); code, out = s.ask('--last')
    return code == 20 and 'before this session:\n- raw.jsonl: 5 of 20 rows gone (by id, first: p0' in out and 'Since this session started:\n- raw.jsonl: 2 of 17 rows gone (by id, first: p3, p4)' in out
@case()
def deleted_file_gets_a_note(s):
    os.remove(s.w + '/raw.jsonl'); s.ev('Stop'); n = [json.loads(x) for x in open(s.d + '/store/gone.jsonl')]; jl(s.w + '/raw.jsonl', ROWS); code, out = s.ask()
    return len(n) == 1 and n[0]['says'] == 'raw.jsonl: the file is gone' and n[0]['after'] is None and code == 0 and out.count('not so now: raw.jsonl: the file is gone') == 1
@case()
def deleted_between_sessions_gets_a_note(s):
    s.ev('Stop'); os.remove(s.w + '/raw.jsonl'); s.ev('SessionStart', 's2'); n = [json.loads(x) for x in open(s.d + '/store/gone.jsonl')]; jl(s.w + '/raw.jsonl', ROWS)
    return len(n) == 1 and n[0]['session'] == 's2' and 'it had 20 rows, since ' in n[0]['says'] and s.ask('--about', s.w + '/raw.jsonl')[0] == 22 and s.ask('--last')[1].count('the file is gone') == 1
@case(env={'CUTWATCH_DAYS': '0'})
def zero_days(s):
    jl(s.w + '/raw.jsonl', ROWS[3:]); return 'copied 4 data files' in s.first and '3 of 20 rows gone' in s.ev('Stop')
@case()
def same_size_and_time_between_sessions(s):
    p = s.w + '/raw.jsonl'; t = os.stat(p); jl(p, [{**r, 'id': 'x0'} if r['id'] == 'p5' else r for r in ROWS]); os.utime(p, ns=(t.st_atime_ns, t.st_mtime_ns))
    return os.stat(p).st_size == t.st_size and '1 of 20 rows gone (by id, first: p5)' in s.ev('SessionStart', 's2')
@case()
def same_size_and_time_in_a_session(s):
    p = s.w + '/raw.jsonl'; t = os.stat(p); jl(p, [{**r, 'id': 'x0'} if r['id'] == 'p5' else r for r in ROWS]); os.utime(p, ns=(t.st_atime_ns, t.st_mtime_ns))
    return '1 of 20 rows gone (by id, first: p5)' in s.ev('Stop')
@case()
def unreadable_and_then_shorter(s):
    p = s.w + '/raw.jsonl'; open(p, 'a').write('{"id"'); a = s.ev('SessionStart', 's2'); os.utime(p, (1, 1)); b = s.ev('SessionStart', 's3'); jl(p, ROWS[3:]); c = s.ev('SessionStart', 's4')
    return "can't read" in a and 'Before' not in b and 'raw.jsonl: 3 of 20 rows gone' in c
@case()
def unreadable_and_then_whole_again(s):
    p = s.w + '/raw.jsonl'; open(p, 'a').write('{"id"'); s.ev('SessionStart', 's2'); jl(p, ROWS); a = s.ev('SessionStart', 's3'); jl(p, ROWS[3:])
    return 'Before' not in a and '3 of 20' in s.ev('SessionStart', 's4')
@case()
def since_is_when_it_was_last_whole(s):
    p = s.w + '/raw.jsonl'; f = s.d + '/store/' + [n for n in os.listdir(s.d + '/store') if n.startswith('last-')][0]
    x = json.load(open(f)); x['at'] = 'THEN'; json.dump(x, open(f, 'w')); open(p, 'a').write('{"id"'); s.ev('SessionStart', 's2'); jl(p, ROWS[3:])
    return 'since THEN' in s.ev('SessionStart', 's3')
@case()
def longer_value_only_when_asked(s):
    jl(s.w + '/raw.jsonl', [{**r, 'note': 'as measured, then corrected'} if r['id'] in ('p4', 'p9') else r for r in ROWS])      # "measured," is another word
    jl(s.w + '/sub/deep.jsonl', [{**r, 'note': 'not as measured'} if r['id'] == 'p2' else r for r in ROWS[:5]])
    said, (code, out) = s.ev('Stop'), s.ask()
    return 'deep' not in said and 'note: text gone in 2 rows' in said and code == 20 and \
        'not a loss, sub/deep.jsonl: note: words added and none gone in 1 rows (first: p2, "as measured" is now "not as measured")' in out.replace('\\', '/') and 'not a loss, raw' not in out
@case()
def longer_value_alone_is_exit_0(s):
    jl(s.w + '/raw.jsonl', [{**r, 'note': 'as measured twice'} for r in ROWS])
    code, out = s.ask()
    return s.ev('Stop') == '' and code == 0 and 'words added and none gone in 20 rows (first: p0' in out and out.rstrip().endswith('nothing gone')
@case()
def longer_too_long_to_show(s):
    jl(s.w + '/raw.jsonl', [{**r, 'note': r['note'] + ' and then checked again by somebody else'} if r['id'] == 'p7' else r for r in ROWS])
    return 'words added and none gone in 1 rows (first: p7)' in s.ask()[1]
@case()
def not_longer(s):
    """a filled gap, another order of the words, a new field, a new row"""
    jl(s.w + '/raw.jsonl', [{**r, 'note': 'measured as', 'new': 'x y'} for r in ROWS] + [{'id': 'p99', 'seq': 'A', 'note': 'as measured'}])
    table(s.w + '/t.csv', PLAIN[::-1])
    return 'not a loss' not in s.ask()[1]
@case()
def longer_beside_a_shared_id(s):
    twice = ROWS + [ROWS[3]]
    jl(s.w + '/raw.jsonl', twice); s.ev('SessionStart', 's2')
    jl(s.w + '/raw.jsonl', [{**r, 'note': 'not as measured'} if r['id'] == 'p5' else r for r in twice])
    return 'in 1 rows (first: p5, ' in s.ask('--session', 's2')[1]

FULL = os.path.exists('/dev/full')        # Linux has it, macOS and Windows don't
@case()
def disk_full_for_the_note(s):
    if not FULL: return True
    os.symlink('/dev/full', s.d + '/store/gone.jsonl'); jl(s.w + '/raw.jsonl', ROWS[3:]); m = s.ev('Stop')
    return '3 of 20 rows gone' in m and "I can't write this down in gone.jsonl (No space left" in m and s.ev('Stop') == ''
@case()
def not_delivered_at_stop(s):
    if not FULL: return True
    jl(s.w + '/raw.jsonl', ROWS[3:]); code, err = s.lost('Stop')
    return code == 1 and "couldn't deliver" in err and '3 of 20 rows gone' in err and 'Exception ignored' not in err and '3 of 20 rows gone' in s.ev('Stop') and s.ev('Stop') == ''
@case()
def not_delivered_at_the_last_stop(s):
    if not FULL: return True
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); s.lost('Stop')
    return '3 of 20 rows gone' in s.ev('SessionStart', 's2') and 'gone' not in s.ev('SessionStart', 's3')
@case()
def not_delivered_at_the_start(s):
    if not FULL: return True
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); s.lost('SessionStart', 's2'); m = s.ev('Stop', 's2')
    return m.startswith('cutwatch, Before this session started:\n- raw.jsonl: 3 of 20 rows gone') and 'since this' not in m and s.ev('Stop', 's2') == '' and 'gone' not in s.ev('SessionStart', 's3')
@case()
def not_delivered_and_then_more_goes(s):
    if not FULL: return True
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); s.lost('SessionStart', 's2'); jl(s.w + '/raw.jsonl', ROWS[5:]); m = s.ev('Stop', 's2')
    return m.index('3 of 20 rows gone') < m.index('since this session started') < m.index('2 of 17 rows gone')
@case()
def told_at_the_start_not_again_at_stop(s):
    s.ev('Stop'); jl(s.w + '/raw.jsonl', ROWS[3:]); return '3 of 20' in s.ev('SessionStart', 's2') and s.ev('Stop', 's2') == ''
@case()
def locked_memory_is_kept(s):
    if os.name == 'nt': return True
    f = glob.glob(s.d + '/store/last-*.json')[0]; jl(s.w + '/raw.jsonl', ROWS[3:]); os.chmod(f, 0); m = s.ev('SessionStart', 's2'); s.ev('Stop', 's2'); os.chmod(f, 0o600)
    return "I can't read last-" in m and '3 of 20 rows gone' in s.ev('SessionStart', 's3')
@case()
def broken_memory_is_replaced(s):
    f = glob.glob(s.d + '/store/last-*.json')[0]; open(f, 'w').write('{"at": '); m = s.ev('SessionStart', 's2'); jl(s.w + '/raw.jsonl', ROWS[3:])
    return 'not JSON' in m and '3 of 20 rows gone' in s.ev('SessionStart', 's3')
@case()
def memory_that_cannot_be_kept(s):
    """nothing gone, and it says that it failed"""
    if os.name == 'nt': return True
    os.chmod(s.d + '/store/s1', 0o500); m = s.ev('Stop'); os.chmod(s.d + '/store/s1', 0o700)
    return m.startswith('cutwatch failed: PermissionError')

# Wrong on Windows and known: cutwatch doesn't close its files to other users there (README, "It copies your data").
KNOWN = {'only_you_can_open_the_store', 'only_you_can_open_the_notes', 'only_you_can_open_what_it_remembers'} if os.name == 'nt' else set()

def cases_only(known=KNOWN, tool=HERE + '/cutwatch.py'):
    """0 if exactly the known ones are wrong. A new one is 1, and so is a known one that has come right: then the list is out of date."""
    bad = run(tool)
    print(f'{len(CASES) - len(bad)} of {len(CASES)} right')
    for n in bad:
        print('  known:' if n in known else '  NEW:', n)
    for n in sorted(known - set(bad)):
        print('  right now, take it off the list:', n)
    return int(set(bad) != known)

def run(tool, all_=True):
    bad = []
    for name, (f, env) in reversed(CASES.items()):
        if bad and not all_:        # one is enough for a broken copy
            break
        with tempfile.TemporaryDirectory() as d:
            s = Session(tool, d, env)
            try:
                s.first = s.ev('SessionStart')
                ok = f(s)
            except Exception as e:
                ok = False; name += f' ({type(e).__name__}: {e})'
            if not ok:
                bad.append(name)
    return bad

BREAK = [
    ("start of {session}, {when}", "start of {session}"),
    ("{receipt(d, sha)}", ""),
    ('the file is gone. Copy: {copy}{receipt(d, was["sha"])}', "the file is gone. Copy: {copy}"),
    ("{'; '.join(gone)}. Copy: {copy}{receipt(d, was['sha'])}", "{'; '.join(gone)}. Copy: {copy}"),
    ("{receipt(d, was['sha'])}\", False", "\", False"),
    ("+ DAYS * 86400\n", "\n"),
    ("os.path.getmtime(os.path.join(d, 'files'))", "os.path.getmtime(os.path.join(d, 'record.json'))"),
    ("endswith(': no rows') or not os.path.getsize(after)", "endswith('?') or not os.path.getsize(after)"),
    (" or not os.path.getsize(after)", ""),
    ("if untouched(now, was['stamp']):", "if now[0] >= 0:"),
    ("news = [x for x in found if [x[0], x[1]] not in rec['told']]", "news = found"),
    ("    if os.path.exists(os.path.join(d, 'record.json')):\n        return None", "    pass"),
    ("if was['sha'] in fresh.values() or", "if"),
    ("if len(same) != 1:", "if not same:"),
    ("if both * 2 < len(b) or", "if"),
    ("or both == len(a)", ""),
    ("            if is_rows(copy) is not False:\n                out.append", "            if False:\n                out.append"),
    ("find_key(a, b), [], []\n    if not key:", "None, [], []\n    if False:"),
    ("parts = split(a, b)\n        if parts:\n            key, a, b, twice", "parts = None\n        if parts:\n            key, a, b, twice"),
    ("if key is None or len(many[key]) * 2 < len(a):", "if key is None:"),
    ("        if fewer[x[1]]:", "        if True:"),
    ("if short(x) and short(y) else", "if True else"),
    ("    if changed:\n", "    if False:\n"),
    ("if size > FILE_MB * 1e6 or", "if False and"),
    ("> DAYS * 86400", "> 1e12"),
    ("and os.path.isdir(d) and", "and os.path.isfile(r) and"),
    ("return start(session, os.path.abspath(e.get('cwd') or '.'))", "start(session, os.path.abspath(e.get('cwd') or '.'))"),
    ("if still or any(x[3] for x in found):", "if still:"),
    ("root, out = rec['root'], []", "root, out = os.getcwd(), []"),
    ("if gone:\n            out", "if False:\n            out"),
    (" + note(session, rec['root'], news))", ")"),
    ("            shas.add(n['before'])", "            pass"),
    ("if n['after'] in shas:", "if True:"),
    ("            out.append((n, back(n, notes[:i])))\n", "            out.append((n, back(n, notes[:i]))); shas.discard(n['after'])\n"),
    ("back(n, notes[:i])", "[]"),
    ("back(n, notes[:i])", "back(n, notes[:i] + notes[i + 1:])"),
    ("for g in x['gone'] if g not in set(n['gone'])]", "for g in x['gone']]"),
    ("return 20 if notes else 22", "return 20"),
    ("os.O_CREAT, 0o600", "os.O_CREAT, 0o644"),
    ("os.chmod(d, 0o700)", "pass"),
    ("            lost.append(cc.label((x,)) if key else f'row {n}')", "            pass"),
    ("            lost += [cc.label((r[key],)) if key else f'row {n}' for n, r in enumerate(a, 1)]", "            pass"),
    ("    less, keep = since_last(session, root, list(rec['files']), rec['before'])", "    less, keep = [], lambda: 0"),
    ("        unwritten = note(session, root, less)\n", ""),
    ("        save(folder(session), rec)\n        keep()\n", "        save(folder(session), rec)\n"),
    ("0 if str(e).endswith(': no rows') or not os.path.getsize(p) else None", "None"),
    ("    if was['ids'] and now['rows']:", "    if False:"),
    ("    if now['rows'] < was['rows'] or lost:", "    if lost:"),
    ("    if now['rows'] < was['rows'] or lost:", "    if now['rows'] < was['rows']:"),
    ("' or changed' * any(left.values())", "' or changed'"),
    ("' or changed' * any(left.values())", "''"),
    ("                left[x] -= 1\n            else:\n                lost.append(f'row {n}')", "                pass\n            else:\n                lost.append(f'row {n}')"),
    ("for f, x in r.items() if f in fields}", "for f, x in r.items()}"),
    (" if once[x] == have[x] == 1]", " if have[x]]"),
    (" if m < n]", " if m != n]"),
    ("words_in(now[x], was['fields'])", "words_in(now[x], now[x])"),
    ("    if not was.get('words'):        # an older cutwatch wrote it\n        return []\n", "    was = {'words': [9] * 99, **was}\n"),
    (" if once[x] == have[x] == 1]", "]"),
    (" or [f'row {n + 1}' for n in range(len(was.get('sums') or []))]", ""),
    ("if was and 'words' in was and untouched(", "if was and untouched("),
    ("if was and 'words' in was and was['sha']", "if was and was['sha']"),
    ("    if now['rows'] is None:", "    if False:"),
    ("        elif was['rows'] and was['sha'] not in", "        elif was['sha'] not in"),
    (" and was['sha'] not in (x['sha'] for x in files.values()):", ":"),
    (" if x['sha'] == sha else ''", ""),
    ("os.O_TRUNC, 0o600", "os.O_TRUNC, 0o644"),
    ("if set(have) != {''}:", "if True:"),
    ("        if key and many[key] * 2 < len(a):", "        if key and many[key] < len(a):"),
    ("        if key and many[key] * 2 < len(a):", "        if False:"),
    ("(cc.Counter(was['ids']) - have).elements()", "was['ids'] if x not in have"),
    ("            files.setdefault(name, was) ", "            pass "),
    ("    if not names and not rec['not_watched'] and not less:", "    if not names and not rec['not_watched']:"),
    (", s.st_ctime_ns]", "]"),
    ("if was and was['rows'] and now['rows'] is None:", "if False:"),
    ("                if now['sha'] == was.get('bad'):", "                if False:"),
    (", 'at': was.get('at', last['at'])}", "}"),
    (" and not cc.words_gone(old, new):", ":"),
    ("len(new.split()) > len(old.split())", "new != old"),
    ("            key, a, b = parts[:3]", "            pass"),
    ("        if more:\n            print(", "        if more and found:\n            print("),
    ("            if was:", "            if False:"),
    (" and n['file'] in whole and", " and"),
    (" and n['before'] in started:", ":"),
    ("for x in less)\n        save(d, rec)\n", "for x in less)\n"),
    ("        if unread and 'not JSON' not in unread:", "        if False:"),
    ("        if unread and 'not JSON' not in unread:", "        if unread:"),
    ("        save(folder(session), rec)\n        keep()\n", "        keep()\n"),
    ("            save(d, rec)\n    if not names", "            pass\n    if not names"),
    ("    say = [rec.pop('untold', '')] ", "    say = [''] "),
    ("    say = [rec.pop('untold', '')] ", "    say = [rec.get('untold', '')] "),
    ("    except OSError as e:                        # can't open it", "    except ZeroDivisionError as e:                        # can't open it"),
    ("    sys.stdout.flush()\n", ""),
    ("            return 1\n        try:", "        try:"),
    ("            os.dup2(os.open(os.devnull, os.O_WRONLY), 1) ", "            pass "),
    ("            if not say:\n                tell(", "            if False:\n                tell("),
    ("    if still or any(", "    if any("),
    ("            still.append(f'{name}: {less[0]}{end}')", "            still.append(line)"),
    ("            put_right.append(line.split('. Copy: ')[0])", "            pass"),
    ("            less = [f'the file is gone, it had {was[\"rows\"]} rows']", "            less = None"),
    ("if d != but and os", "if os"),
    ("{receipt(d, was[\"sha\"])}', True, {'before': was['sha'], 'after': None, 'gone': []}", "{receipt(d, was[\"sha\"])}', True, None"),
    ("""rows', {'before': was['sha'], 'after': None, 'gone': []}""", "rows', None"),
    ("n['session'] == session and n['file']", "n['file']"),
    ("            if n['session'] == session and", "            if False and"),
    ("                except ValueError:\n                    bad += 1", "                except ZeroDivisionError:\n                    bad += 1"),
]

if __name__ == '__main__':
    if sys.argv[1:] == ['--cases']:
        sys.exit(cases_only())
    bad = run(HERE + '/cutwatch.py')
    print(f'{len(CASES) - len(bad)} of {len(CASES)} right', *bad, sep='\n  ', flush=True)
    src = open(HERE + '/cutwatch.py').read()
    for old, _ in BREAK:
        assert src.count(old) == 1, old
    def broken(x):
        old, new = x
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(HERE + '/cutcheck.py', d); open(d + '/cutwatch.py', 'w').write(src.replace(old, new))
            return old, run(d + '/cutwatch.py', all_=False)
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        missed = [old for old, b in pool.map(broken, BREAK) if not b]
    for old in missed:
        print('NOT CAUGHT:', old[:70])
    print(f'{len(BREAK) - len(missed)} of {len(BREAK)} broken copies caught')
    sys.exit(bool(bad or missed))
