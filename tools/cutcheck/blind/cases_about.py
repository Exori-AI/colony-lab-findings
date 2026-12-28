"""16 black-box cases for `python3 cutwatch.py --about FILE`, written from README.md alone."""
import csv
import io
import json
import os


def _write(w, name, text):
    path = os.path.join(w, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def _table(w, name, rows, sep=',', fields=None):
    out = io.StringIO()
    wr = csv.DictWriter(out, fieldnames=fields or list(rows[0]), delimiter=sep, lineterminator='\n')
    wr.writeheader()
    wr.writerows(rows)
    _write(w, name, out.getvalue())


def _jsonl(w, name, rows):
    _write(w, name, ''.join(json.dumps(r) + '\n' for r in rows))


def _without(rows, field, *gone):
    left = [r for r in rows if r[field] not in gone]
    assert len(left) < len(rows)
    return left


def _samples(prefix, n, field='id'):
    words = ['amber', 'basalt', 'cedar', 'delta', 'ember']
    return [{field: '%s-%03d' % (prefix, i), 'label': words[i % 5], 'amount': str(i * 7 + 100)}
            for i in range(1, n + 1)]


def _csv_ids(w, session):
    rows = _samples('PRT', 15)
    _table(w, 'proteins.csv', rows)
    session(lambda: _table(w, 'proteins.csv', _without(rows, 'id', 'PRT-003', 'PRT-008', 'PRT-015')))


NOID = [{'sentence': 'observation number %d was written down by the night shift' % (i * 11),
         'mood': 'calm' if i % 2 else 'tense'} for i in range(1, 15)]


def _no_id(w, session):
    _table(w, 'notes.csv', NOID)
    session(lambda: _table(w, 'notes.csv', NOID[:4] + NOID[5:9] + NOID[10:]))


def _chain(w, session):
    a = _samples('SMP', 16, 'sample_id')
    b = _without(a, 'sample_id', 'SMP-002')
    c = _without(b, 'sample_id', 'SMP-009')
    d = _without(c, 'sample_id', 'SMP-014')
    _jsonl(w, 'samples.jsonl', a)
    session(lambda: _jsonl(w, 'samples.jsonl', b))
    session(lambda: None)
    session(lambda: _jsonl(w, 'samples.jsonl', c))
    session(lambda: _jsonl(w, 'samples.jsonl', d))


def _renamed_after(w, session):
    rows = _samples('TUB', 14)
    _table(w, 'tubes.tsv', rows, sep='\t')
    session(lambda: _table(w, 'tubes.tsv', _without(rows, 'id', 'TUB-006'), sep='\t'))
    os.makedirs(os.path.join(w, 'signed'))
    os.rename(os.path.join(w, 'tubes.tsv'), os.path.join(w, 'signed', 'release_final.tsv'))


def _renamed_between(w, session):
    a = _samples('ORD', 14)
    b = _without(a, 'id', 'ORD-004')
    c = _without(b, 'id', 'ORD-011')
    _table(w, 'orders.csv', a)
    session(lambda: _table(w, 'orders.csv', b))
    session(lambda: os.rename(os.path.join(w, 'orders.csv'), os.path.join(w, 'orders_clean.csv')))
    session(lambda: _table(w, 'orders_clean.csv', c))


def _byte_after(w, session):
    rows = _samples('VAL', 14)
    _table(w, 'values.csv', rows)
    session(lambda: _table(w, 'values.csv', _without(rows, 'id', 'VAL-005')))
    path = os.path.join(w, 'values.csv')
    with open(path, 'rb') as f:
        data = f.read()
    assert data.endswith(b'198\n')
    with open(path, 'wb') as f:
        f.write(data[:-2] + b'9\n')


def _added_between(w, session):
    a = _samples('USR', 14)
    b = _without(a, 'id', 'USR-003')
    c = b + [{'id': 'USR-901', 'label': 'fresh', 'amount': '5'}]
    d = _without(c, 'id', 'USR-010')
    _jsonl(w, 'users.jsonl', a)
    session(lambda: _jsonl(w, 'users.jsonl', b))
    session(lambda: _jsonl(w, 'users.jsonl', c))
    session(lambda: _jsonl(w, 'users.jsonl', d))


def _nothing_gone(w, session):
    rows = _samples('LOG', 13)
    _table(w, 'log.csv', rows)
    session(lambda: _table(w, 'log.csv', rows[::-1] + [{'id': 'LOG-500', 'label': 'late', 'amount': '1'}]))


def _column_gone(w, session):
    rows = [dict(r, curator='person%d' % i) for i, r in enumerate(_samples('GEN', 13), 1)]
    _write(w, 'genes.json', json.dumps(rows, indent=1))
    left = [{k: v for k, v in r.items() if k != 'curator'} for r in rows]
    session(lambda: _write(w, 'genes.json', json.dumps(left, indent=1)))


def _plain_text(w, session):
    lines = ['line %d about the zeppelin%d landing\n' % (i, i) for i in range(1, 16)]
    _write(w, 'diary.txt', ''.join(lines))
    session(lambda: _write(w, 'diary.txt', ''.join(lines[:6] + lines[9:])))


def _broken_neighbour(w, session):
    good, bad = _samples('AAA', 14), _samples('BBB', 14)
    _table(w, 'intact.csv', good)
    _jsonl(w, 'shattered.jsonl', bad)

    def change():
        _table(w, 'intact.csv', _without(good, 'id', 'AAA-007'))
        with open(os.path.join(w, 'shattered.jsonl'), 'wb') as f:
            f.write(b'\x00\xff\xfe{{{ not json \x80\x81\n' * 5)
    session(change)


def _json_object(w, session):
    settings = {'setting%02d' % i: {'value': i, 'unit': 'mm'} for i in range(1, 15)}
    left = {k: v for k, v in settings.items() if k not in ('setting04', 'setting09')}
    _write(w, 'settings.json', json.dumps(settings, indent=1))
    session(lambda: _write(w, 'settings.json', json.dumps(left, indent=1)))


def _shared_id(w, session):
    rows = _samples('DUP', 13)
    rows.append({'id': 'DUP-005', 'label': 'second', 'amount': '9999'})
    _table(w, 'dups.csv', rows)
    session(lambda: _table(w, 'dups.csv', rows[:-1]))


def _there_and_back(w, session):
    def rows(status):
        return [dict(r, status=status if r['id'] == 'QCR-006' else 'passed') for r in _samples('QCR', 14)]
    _table(w, 'checks.csv', rows('failed'))
    session(lambda: _table(w, 'checks.csv', rows('done')))
    session(lambda: _table(w, 'checks.csv', rows('failed')))


def _restored(w, session):
    rows = _samples('RST', 14)
    _jsonl(w, 'stock.jsonl', rows)
    session(lambda: _jsonl(w, 'stock.jsonl', _without(rows, 'id', 'RST-008', 'RST-009')))
    session(lambda: _jsonl(w, 'stock.jsonl', rows))


def _all_rows_out(w, session):
    rows = _samples('EMP', 12)
    _table(w, 'readings.csv', rows)
    session(lambda: _table(w, 'readings.csv', [], fields=list(rows[0])))


CASES = [
    # "prints what went on the way to exactly this version"; exit 20 "something is gone"; "Rows are matched by id".
    {'name': 'CSV with id: three rows gone in one session', 'play': _csv_ids, 'ask': 'proteins.csv',
     'exit': 20, 'has': ['3 of 15 rows gone', 'PRT-003', 'PRT-008', 'PRT-015'], 'hasnt': ['PRT-004', 'PRT-014']},
    # "Otherwise whole rows are matched"; "Without an id field the names are only row numbers of the old file."
    {'name': 'CSV without an id field: count given, contents not', 'play': _no_id, 'ask': 'notes.csv',
     'exit': 20, 'has': ['2 of 14 rows gone'], 'hasnt': [NOID[4]['sentence'], NOID[9]['sentence']]},
    # "through earlier sessions too"; "The line names the field: `by sample_id`."
    {'name': 'JSONL: losses in three sessions, with an idle session in between', 'play': _chain,
     'ask': 'samples.jsonl', 'exit': 20, 'has': ['SMP-002', 'SMP-009', 'SMP-014', 'by sample_id'],
     'hasnt': ['SMP-003', 'SMP-010']},
    # "also if the file was renamed since"; "`--about` goes by content."
    {'name': 'TSV moved to a subfolder under a new name after the last note', 'play': _renamed_after,
     'ask': 'signed/release_final.tsv', 'exit': 20, 'has': ['TUB-006'], 'hasnt': ['TUB-007']},
    # "through earlier sessions too, also if the file was renamed since"; a pure rename "isn't mentioned".
    {'name': 'renamed in a session between two losses', 'play': _renamed_between, 'ask': 'orders_clean.csv',
     'exit': 20, 'has': ['ORD-004', 'ORD-011'], 'hasnt': ['ORD-005']},
    # "One changed byte since the last note ... and it finds nothing"; exit 22 "no note on this exact version".
    {'name': 'one byte changed after the last note', 'play': _byte_after, 'ask': 'values.csv',
     'exit': 22, 'has': [], 'hasnt': ['VAL-005']},
    # "a session in between that changed the file without a loss, and it ... stops there"
    {'name': 'a session that only added a row lies between two losses', 'play': _added_between,
     'ask': 'users.jsonl', 'exit': 20, 'has': ['USR-010'], 'hasnt': ['USR-003']},
    # "Added rows and a new order are not mentioned", so there is no note: exit 22, not 0.
    {'name': 'nothing gone: rows reversed and one added', 'play': _nothing_gone, 'ask': 'log.csv',
     'exit': 22, 'has': [], 'hasnt': ['LOG-001', 'LOG-500']},
    # "words or fields gone from the rows that are left"; "For each field it names the first row"
    {'name': 'JSON list: one field dropped from every row, all rows kept', 'play': _column_gone,
     'ask': 'genes.json', 'exit': 20, 'has': ['curator', 'GEN-001'], 'hasnt': ['rows gone']},
    # "What it says" covers `.jsonl`, `.json`, `.csv` or `.tsv`; so no note on a .txt: exit 22, not 0.
    {'name': 'plain text file lost lines', 'play': _plain_text, 'ask': 'diary.txt',
     'exit': 22, 'has': [], 'hasnt': ['zeppelin7', 'zeppelin8', 'zeppelin9']},
    # "what went on the way to exactly this version": the unreadable neighbour is not part of that.
    {'name': 'row gone, while another file in the same session became unreadable', 'play': _broken_neighbour,
     'ask': 'intact.csv', 'exit': 20, 'has': ['AAA-007'], 'hasnt': ['shattered.jsonl', 'BBB-']},
    # "A `.json` file that isn't a list of rows is never mentioned, whatever happens to it."
    {'name': 'JSON object lost two entries', 'play': _json_object, 'ask': 'settings.json',
     'exit': 22, 'has': [], 'hasnt': ['setting04', 'setting09']},
    # "If some rows share an id, those are matched whole and the others by id"
    {'name': 'one of two rows with the same id gone', 'play': _shared_id, 'ask': 'dups.csv',
     'exit': 20, 'has': ['1 of 14 rows gone', 'DUP-005'], 'hasnt': ['DUP-004', 'DUP-013']},
    # `(first: P003, "failed" is now "done")` + "through earlier sessions too"; the history here is a circle.
    {'name': 'value changed and changed back: both losses lead to this version', 'play': _there_and_back,
     'ask': 'checks.csv', 'exit': 20,
     'has': ['status', 'QCR-006', '"failed" is now "done"', '"done" is now "failed"'], 'hasnt': ['QCR-007']},
    # "goes by content"; "no note on this exact version": the only note leads to the shorter version.
    {'name': 'rows gone, then the exact original put back in the next session', 'play': _restored,
     'ask': 'stock.jsonl', 'exit': 22, 'has': [], 'hasnt': ['RST-008', 'RST-009']},
    # "a data file that was emptied"; "a file with all its rows taken out ... It's now \"all rows gone\"."
    {'name': 'CSV with only its header left', 'play': _all_rows_out, 'ask': 'readings.csv',
     'exit': 20, 'has': ['rows gone'], 'hasnt': []},
]

OPEN = """
1. A file that became unreadable during a session: is that a "loss it reports" with its own note, and does --about on it give 20 or 22?
2. --about on a path that doesn't exist (deleted file) or that the user may not open: exit 2 or 22, and what is printed?
3. --about on a new file that looks made from an old one with fewer rows: is that noted in gone.jsonl, and is the exit then 21, 20 or 22?
4. A file renamed AND shortened in one session: counts as deleted plus a new file; whether --about on the new name links to the old one isn't said.
5. More than three rows gone in one note: does --about print all the stored names or only the first few?
6. Two files with the same content at the end (for example both emptied to zero bytes) but different histories: are both histories printed?
7. The order in which several sessions are printed, oldest or newest first.
8. Whether --about says that the trail stopped at a version without a note, when it found at least one note.
9. How row numbers are written for files without an id field, and whether counting starts at the header or at the first data row.
"""
