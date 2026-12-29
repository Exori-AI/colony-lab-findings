"""14 cases: what the next session start says about files without an id field.

Written from README.md alone, without seeing cutwatch.py or its tests.
"""
import csv
import json
import os

HEAD = 'Before this session started:'


def nothing(w):
    pass


def put(w, name, text):
    path = os.path.join(w, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def table(w, name, head, rows):
    path = os.path.join(w, name)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        out = csv.writer(f, delimiter='\t' if name.endswith('.tsv') else ',',
                         lineterminator='\n')
        out.writerow(head)
        out.writerows(rows)


def lines(w, name, rows):
    put(w, name, ''.join(json.dumps(r) + '\n' for r in rows))


def without(rows, *numbers):
    """The rows without the ones with these numbers, counted from 1."""
    return [r for n, r in enumerate(rows, 1) if n not in numbers]


# 1. one value edited, file size and date left as they were
C1 = [['city%02d' % n, str(100 + n)] for n in range(1, 13)]


def edit_same_size(w):
    path = os.path.join(w, 't.csv')
    st = os.stat(path)
    rows = [list(r) for r in C1]
    rows[6][1] = '999'
    table(w, 't.csv', ['city', 'count'], rows)
    os.utime(path, ns=(st.st_atime_ns, st.st_mtime_ns))


# 2. five scattered rows out of a .tsv; idx and keyword only look like ids
C2 = [[str(n), 'word%02d' % n, 'text %d' % n] for n in range(1, 21)]
H2 = ['idx', 'keyword', 'text']

# 3. .json: one row out, the rest reversed, re-indented and escaped otherwise
C3 = [{'name': 'José %d' % n, 'place': '東京', 'n': n} for n in range(1, 9)]


def rewrite_json(w):
    put(w, 'people.json', json.dumps(without(C3, 4)[::-1], indent=4))


# 4. .jsonl with equal rows in it: another order and added rows
C4 = [{'level': 'info', 'msg': 'm%d' % (n % 4)} for n in range(10)]


def shuffle_and_add(w):
    lines(w, 'log.jsonl', [{'level': 'warn', 'msg': 'new'}] + C4[5:] + C4[:5]
          + [{'level': 'info', 'msg': 'm1'}])


# 5. .csv: a new column, put in front of the old ones
C5 = [['name%d' % n, str(n * 3)] for n in range(1, 11)]

# 6. .tsv: one column edited in every row
C6 = [['sample %d' % n, 'raw'] for n in range(1, 9)]

# 7. .json: two rows out and five in, so the file got longer
C7 = [{'q': 'question %d' % n, 'a': 'answer %d' % n} for n in range(1, 11)]


def lose_two_add_five(w):
    new = [{'q': 'extra %d' % n, 'a': 'extra'} for n in range(5)]
    put(w, 'qa.json', json.dumps(without(C7, 3, 8) + new))


# 8. A, A, B becomes A, B, B: same number of rows, same set of rows
A, B = ['red', '1'], ['blue', '2']

# 9. .jsonl with equal rows made unique, as `sort -u` would
C9 = [{'word': x} for x in 'one two two three three three four five six'.split()]


def dedupe(w):
    lines(w, 'words.jsonl',
          [{'word': x} for x in 'five four one six three two'.split()])


# 10. a loss in the session, then another one after its stop
C10 = [['line %d' % n, 'x%d' % n] for n in range(1, 13)]

# 11. .csv with line breaks, commas and quotes inside fields
C11 = [['first\nsecond\n\nfourth', 'a,b'], ['plain', 'c'],
       ['say "hi"\nagain', 'd'], ['x', 'e,\nf'], ['y', 'g']]

# 12. .jsonl: a new field in every row and one row out
C12 = [{'text': 'sentence %d' % n, 'lang': 'en'} for n in range(1, 21)]


def label_and_lose(w):
    lines(w, 'train.jsonl', [dict(r, label='ok') for r in without(C12, 13)])


# 13. the limit: "above 10,000 rows" only the number, at 10,000 still the rows
BIG = [{'v': 'big %d' % n} for n in range(1, 10051)]
EDGE = [['edge %d' % n] for n in range(1, 10001)]


def big_before(w):
    lines(w, 'big.jsonl', BIG)
    table(w, 'edge.csv', ['v'], EDGE)


def big_between(w):
    lines(w, 'big.jsonl', without(BIG, 5, 6, 7))
    table(w, 'edge.csv', ['v'], without(EDGE, 9000))


# 14. .tsv moved to a folder below with another name, not a byte changed
def move(w):
    os.makedirs(os.path.join(w, 'archive'))
    os.rename(os.path.join(w, 'plain.tsv'),
              os.path.join(w, 'archive', 'old.tsv'))


CASES = [
    {'name': 'csv: one value edited, same size and date',
     'before': lambda w: table(w, 't.csv', ['city', 'count'], C1),
     'during': nothing,
     'between': edit_same_size,
     'has': [HEAD, '- t.csv: 12 rows then, 12 now; 1 of the old ones gone or '
             'changed (no id to go by, first: row 7), since 20'],
     'hasnt': ['row 8']},

    {'name': 'tsv: five scattered rows gone, idx and keyword are no ids',
     'before': lambda w: table(w, 'terms.tsv', H2, C2),
     'during': nothing,
     'between': lambda w: table(w, 'terms.tsv', H2,
                                without(C2, 2, 5, 9, 14, 20)),
     'has': [HEAD, '- terms.tsv: 20 rows then, 15 now; 5 of the old ones gone '
             '(no id to go by, first: row 2, row 5, row 9), since 20'],
     'hasnt': ['gone or changed', 'by idx', 'by keyword', 'row 14']},

    {'name': 'json: one row gone, the rest reversed and written another way',
     'before': lambda w: put(w, 'people.json',
                             json.dumps(C3, ensure_ascii=False)),
     'during': nothing,
     'between': rewrite_json,
     'has': [HEAD, '- people.json: 8 rows then, 7 now; 1 of the old ones gone '
             '(no id to go by, first: row 4), since 20'],
     'hasnt': ['gone or changed']},

    {'name': 'jsonl: another order and added rows, equal rows in it: silence',
     'before': lambda w: lines(w, 'log.jsonl', C4),
     'during': nothing,
     'between': shuffle_and_add,
     'has': ['cutwatch: copied 1 data file'],
     'hasnt': [HEAD, 'rows then']},

    {'name': 'csv: new column in front of the old ones: silence',
     'before': lambda w: table(w, 'n.csv', ['name', 'score'], C5),
     'during': nothing,
     'between': lambda w: table(w, 'n.csv', ['checked', 'name', 'score'],
                                [['yes'] + r for r in C5]),
     'has': ['cutwatch: copied 1 data file'],
     'hasnt': [HEAD, 'rows then']},

    {'name': 'tsv: one column edited in every row: all of them',
     'before': lambda w: table(w, 's.tsv', ['sample', 'state'], C6),
     'during': nothing,
     'between': lambda w: table(w, 's.tsv', ['sample', 'state'],
                                [[r[0], 'clean'] for r in C6]),
     'has': [HEAD, '- s.tsv: 8 rows then, 8 now; 8 of the old ones gone or '
             'changed (no id to go by, first: row 1, row 2, row 3), since 20'],
     'hasnt': ['row 4']},

    {'name': 'json: two rows gone behind five new ones, file got longer',
     'before': lambda w: put(w, 'qa.json', json.dumps(C7)),
     'during': nothing,
     'between': lose_two_add_five,
     'has': [HEAD, '- qa.json: 10 rows then, 13 now; 2 of the old ones gone or '
             'changed (no id to go by, first: row 3, row 8), since 20'],
     'hasnt': []},

    {'name': 'csv: A,A,B became A,B,B: same count, same set, one A lost',
     'before': lambda w: table(w, 'c.csv', ['colour', 'n'], [A, A, B]),
     'during': nothing,
     'between': lambda w: table(w, 'c.csv', ['colour', 'n'], [A, B, B]),
     'has': [HEAD, '- c.csv: 3 rows then, 3 now; 1 of the old ones gone or '
             'changed (no id to go by, first: row '],
     'hasnt': ['row 3']},

    {'name': 'jsonl: equal rows made unique and sorted: each one counts',
     'before': lambda w: lines(w, 'words.jsonl', C9),
     'during': nothing,
     'between': dedupe,
     'has': [HEAD, '- words.jsonl: 9 rows then, 6 now; 3 of the old ones gone '
             '(no id to go by, first: row '],
     'hasnt': ['gone or changed']},

    {'name': 'csv: a loss in the session and one after it: only the second',
     'before': lambda w: table(w, 'l.csv', ['line', 'x'], C10),
     'during': lambda w: table(w, 'l.csv', ['line', 'x'], without(C10, 2)),
     'between': lambda w: table(w, 'l.csv', ['line', 'x'], without(C10, 2, 7)),
     'has': [HEAD, '- l.csv: 11 rows then, 10 now; 1 of the old ones gone '
             '(no id to go by, first: row 6), since 20'],
     'hasnt': ['12 rows then', 'gone or changed']},

    {'name': 'csv: line breaks inside fields, rows are counted and not lines',
     'before': lambda w: table(w, 'notes.csv', ['note', 'tag'], C11),
     'during': nothing,
     'between': lambda w: table(w, 'notes.csv', ['note', 'tag'],
                                without(C11, 4)),
     'has': [HEAD, '- notes.csv: 5 rows then, 4 now; 1 of the old ones gone '
             '(no id to go by, first: row 4), since 20'],
     'hasnt': ['gone or changed']},

    {'name': 'jsonl: a new field in every row hides one lost row',
     'before': lambda w: lines(w, 'train.jsonl', C12),
     'during': nothing,
     'between': label_and_lose,
     'has': [HEAD, '- train.jsonl: 20 rows then, 19 now; 1 of the old ones '
             'gone (no id to go by, first: row 13), since 20'],
     'hasnt': ['gone or changed']},

    {'name': 'jsonl above 10,000 rows: only the number; csv at 10,000: the row',
     'before': big_before,
     'during': nothing,
     'between': big_between,
     'has': [HEAD, '- big.jsonl: 10050 rows then, 10047 now',
             '- edge.csv: 10000 rows then, 9999 now; 1 of the old ones gone '
             '(no id to go by, first: row 9000), since 20'],
     'hasnt': ['10047 now; ', 'row 5']},

    {'name': 'tsv: moved to a folder below and renamed, unchanged: silence',
     'before': lambda w: table(w, 'plain.tsv', ['sample', 'state'], C6),
     'during': nothing,
     'between': move,
     'has': ['cutwatch: copied 1 data file'],
     'hasnt': [HEAD, 'plain.tsv']},
]
