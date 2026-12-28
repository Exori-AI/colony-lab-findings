"""16 black-box cases for cutwatch.py, README part "Between sessions".

Written from README.md alone, without seeing the tool.
"""
import csv
import io
import json
import os

HEAD = 'Before this session started'


def put(w, name, text):
    path = os.path.join(w, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def table(rows, sep=',', end='\n'):
    out = io.StringIO()
    wr = csv.DictWriter(out, list(rows[0]), delimiter=sep, lineterminator=end)
    wr.writeheader()
    wr.writerows(rows)
    return out.getvalue()


def lines(rows):
    return ''.join(json.dumps(r) + '\n' for r in rows)


def prot(a, b, without=()):
    """Rows P<a>..P<b>, both included, except the numbers in `without`."""
    return [{'id': 'P%03d' % i, 'name': 'protein %d' % i, 'note': 'long note %d' % i}
            for i in range(a, b + 1) if i not in without]


def notes(a, b):
    """Rows without any field that could be an id."""
    return [{'title': 'note %d' % i, 'text': 'some words here %d' % i}
            for i in range(a, b + 1)]


def nothing(w):
    pass


# 1. plain loss, by id; five gone, three named
def b01(w):
    put(w, 'proteins.csv', table(prot(1, 100)))


def h01(w):
    put(w, 'proteins.csv', table(prot(1, 100, (3, 17, 20, 41, 77))))


# 2. no id field, CSV with line breaks inside quoted cells
def multi(n):
    return [{'title': 'note %d' % i, 'text': 'first line %d\nsecond line\nthird line' % i}
            for i in range(1, n + 1)]


def b02(w):
    put(w, 'diary.csv', table(multi(20)))


def h02(w):
    put(w, 'diary.csv', table(multi(16)))


# 3. every row still there, everything else about them changed
def h03(w):
    rows = [{'id': r['id'], 'name': 'x'} for r in prot(1, 35)]
    put(w, 'proteins.csv', table(rows[::-1], end='\r\n'))


def b03(w):
    put(w, 'proteins.csv', table(prot(1, 30)))


# 4. emptied to zero bytes
def b04(w):
    put(w, 'events.jsonl', lines(prot(1, 25)))


def h04(w):
    put(w, 'events.jsonl', '')


# 5. one file deleted, another in a subfolder cut, a third untouched
def samples(without=()):
    return [{'sample_id': 'S%02d' % i, 'value': i * 10} for i in range(1, 13)
            if i not in without]


def b05(w):
    put(w, 'plates.tsv', table(prot(1, 15), sep='\t'))
    put(w, 'sub/samples.json', json.dumps(samples(), indent=1))
    put(w, 'untouched.csv', table(prot(1, 9)))


def h05(w):
    os.remove(os.path.join(w, 'plates.tsv'))
    put(w, 'sub/samples.json', json.dumps(samples((5,)), indent=1))


# 6. JSON cut off in the middle: can't be read any more
def b06(w):
    put(w, 'items.json', json.dumps(prot(1, 20)))


def h06(w):
    text = json.dumps(prot(1, 20))
    put(w, 'items.json', text[:len(text) // 2])


# 7. losses during session 1 (told at its Stop), nothing after it
def b07(w):
    put(w, 'proteins.csv', table(prot(1, 20)))
    put(w, 'extra.jsonl', lines(prot(1, 10)))


def g07(w):
    put(w, 'proteins.csv', table(prot(1, 20, (2, 4, 6))))
    os.remove(os.path.join(w, 'extra.jsonl'))


# 8. a loss during session 1 and a further one after it: only the second counts
def b08(w):
    put(w, 'proteins.csv', table(prot(1, 20)))


def g08(w):
    put(w, 'proteins.csv', table(prot(1, 20, (2, 4, 6))))


def h08(w):
    put(w, 'proteins.csv', table(prot(1, 20, (2, 4, 6, 11, 15))))


# 9. one id replaced by another: same row count, same size, same mtime
def b09(w):
    put(w, 'proteins.csv', table(prot(1, 12)))


def h09(w):
    path = os.path.join(w, 'proteins.csv')
    st = os.stat(path)
    put(w, 'proteins.csv', table(prot(1, 12)).replace('P005', 'P905'))
    os.utime(path, ns=(st.st_atime_ns, st.st_mtime_ns))


# 10. no id field, rows replaced, same number: it can only compare the number
def b10(w):
    put(w, 'notes.jsonl', lines(notes(1, 20)))


def h10(w):
    put(w, 'notes.jsonl', lines(notes(1, 12) + notes(101, 108)))


# 11. things that were never rows, or never watched, all deleted
def b11(w):
    put(w, 'proteins.csv', table(prot(1, 10)))
    put(w, 'config.json', json.dumps({'mode': 'fast', 'ids': [1, 2, 3]}))
    put(w, 'headonly.csv', 'id,name\n')
    put(w, 'node_modules/pkg/dep.csv', table(prot(1, 10)))
    put(w, '.cache/hidden.jsonl', lines(prot(1, 10)))


def h11(w):
    for name in ('config.json', 'headonly.csv', 'node_modules/pkg/dep.csv',
                 '.cache/hidden.jsonl'):
        os.remove(os.path.join(w, name))


# 12. ids, but above 10,000 rows: only the number
def b12(w):
    put(w, 'big.csv', table([{'id': 'R%05d' % i, 'v': i} for i in range(1, 10051)]))


def h12(w):
    put(w, 'big.csv', table([{'id': 'R%05d' % i, 'v': i} for i in range(1, 10041)]))


# 13. made during session 1, then three rows out and ten new ones in
def b13(w):
    put(w, 'other.csv', table(prot(1, 5)))


def g13(w):
    put(w, 'made.jsonl', lines(prot(1, 8)))


def h13(w):
    put(w, 'made.jsonl', lines(prot(1, 18, (2, 5, 7))))


# 14. moved into a subfolder and renamed, not a byte changed
def b14(w):
    put(w, 'genes.csv', table(prot(1, 20)))


def h14(w):
    os.makedirs(os.path.join(w, 'archive'), exist_ok=True)
    os.rename(os.path.join(w, 'genes.csv'), os.path.join(w, 'archive', 'genes_old.csv'))


# 15. renamed and cut: the old name is gone, the new one is a new file
def h15(w):
    os.remove(os.path.join(w, 'genes.csv'))
    put(w, 'shorter.csv', table(prot(1, 20, (3, 8, 9))))


# 16. the id column taken out together with four rows
def h16(w):
    rows = [{'name': r['name'], 'note': r['note']} for r in prot(1, 16)]
    put(w, 'people.csv', table(rows))


def b16(w):
    put(w, 'people.csv', table(prot(1, 20)))


def case(name, before, during, between, has, hasnt):
    return {'name': name, 'before': before, 'during': during, 'between': between,
            'has': has, 'hasnt': hasnt}


CASES = [
    case('cut_csv_by_id', b01, nothing, h01,
         [HEAD + ':', 'proteins.csv: 5 of 100 rows gone (by id, first: P003, P017, P020), since '],
         ['P041', 'P077']),
    case('no_id_linebreaks_in_cells', b02, nothing, h02,
         [HEAD + ':', 'diary.csv: 20 rows then, 16 now'],
         ['by id']),
    case('all_rows_kept_rest_changed', b03, nothing, h03,
         [], [HEAD, 'rows gone']),
    case('emptied_jsonl', b04, nothing, h04,
         [HEAD + ':', 'events.jsonl'], []),
    case('deleted_and_cut_in_subfolder', b05, nothing, h05,
         [HEAD + ':', 'plates.tsv', 'samples.json: 1 of 12 rows gone (by sample_id, first: S05)'],
         ['untouched.csv:']),
    case('json_cut_off', b06, nothing, h06,
         [HEAD + ':', 'items.json'], []),
    case('told_in_session_not_again', b07, g07, nothing,
         [], [HEAD, 'rows gone', 'extra.jsonl']),
    case('only_the_later_loss', b08, g08, h08,
         [HEAD + ':', 'proteins.csv: 2 of 17 rows gone (by id, first: P011, P015)'],
         ['of 20 rows', 'P002', 'Copy:']),
    case('id_swapped_same_size_and_mtime', b09, nothing, h09,
         [HEAD + ':', 'proteins.csv: 1 of 12 rows gone (by id, first: P005)'],
         ['P905']),
    case('no_id_replaced_same_number', b10, nothing, h10,
         [], [HEAD, 'rows then']),
    case('not_rows_or_not_watched', b11, nothing, h11,
         [], [HEAD, 'config.json', 'headonly.csv', 'dep.csv', 'hidden.jsonl']),
    case('over_10000_only_number', b12, nothing, h12,
         [HEAD + ':', 'big.csv: ', ' rows then, ', ' now'],
         ['by id', 'R10041']),
    case('made_in_session_cut_and_grown', b13, g13, h13,
         [HEAD + ':', 'made.jsonl: 3 of 8 rows gone (by id, first: P002, P005, P007)'],
         ['other.csv:']),
    case('moved_unchanged', b14, nothing, h14,
         [], [HEAD]),
    case('renamed_and_cut', b14, nothing, h15,
         [HEAD + ':', 'genes.csv'],
         ['of 20 rows gone', 'shorter.csv: ']),
    case('id_column_dropped_and_cut', b16, nothing, h16,
         [HEAD + ':', 'people.csv: 20 rows then, 16 now'],
         ['by id']),
]
