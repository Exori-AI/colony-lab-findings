"""Black-box cases for cutwatch.py, written from README.md only."""
import csv
import io
import json
import os


# ---- helpers ---------------------------------------------------------------

def path(w, rel):
    p = os.path.join(w, *rel.split('/'))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def put(w, rel, text, encoding='utf-8'):
    with open(path(w, rel), 'w', encoding=encoding, newline='') as f:
        f.write(text)


def get(w, rel, encoding='utf-8'):
    with open(path(w, rel), 'r', encoding=encoding, newline='') as f:
        return f.read()


def table(fields, rows, delimiter=',', quoting=csv.QUOTE_MINIMAL, eol='\n'):
    out = io.StringIO()
    wr = csv.DictWriter(out, fieldnames=fields, delimiter=delimiter,
                        quoting=quoting, lineterminator=eol)
    wr.writeheader()
    wr.writerows(rows)
    return out.getvalue()


def put_table(w, rel, fields, rows, encoding='utf-8', **kw):
    if rel.endswith('.tsv'):
        kw.setdefault('delimiter', '\t')
    put(w, rel, table(fields, rows, **kw), encoding)


def read_table(w, rel, encoding='utf-8'):
    delim = '\t' if rel.endswith('.tsv') else ','
    rd = csv.DictReader(io.StringIO(get(w, rel, encoding), newline=''), delimiter=delim)
    rows = list(rd)
    return list(rd.fieldnames), rows


def put_jsonl(w, rel, rows):
    put(w, rel, ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))


def read_jsonl(w, rel):
    return [json.loads(x) for x in get(w, rel).split('\n') if x.strip()]


def put_json(w, rel, data, **kw):
    kw.setdefault('ensure_ascii', False)
    put(w, rel, json.dumps(data, **kw) + '\n')


def read_json(w, rel):
    return json.loads(get(w, rel))


# ---- 1. CSV, rows filtered out, id column ----------------------------------

def b_proteins(w):
    put_table(w, 'proteins.csv', ['id', 'name', 'length'],
              [{'id': 'P%03d' % i, 'name': 'protein %d' % i, 'length': 100 + i}
               for i in range(1, 11)])


def d_proteins(w):
    f, rows = read_table(w, 'proteins.csv')
    put_table(w, 'proteins.csv', f,
              [r for r in rows if r['id'] not in ('P003', 'P007', 'P009')])


# ---- 2. JSONL cut short, uuid, in folders that only look excluded ----------

EVENTS = 'builds/environment/targets/events.jsonl'


def b_events(w):
    put_jsonl(w, EVENTS, [{'uuid': 'a1f0-%02d' % i, 'action': 'click', 'n': i}
                          for i in range(10)])


def d_events(w):
    put_jsonl(w, EVENTS, read_jsonl(w, EVENTS)[:4])


# ---- 3. TSV, accents stripped ----------------------------------------------

def b_accents(w):
    names = ['Zoë Müller', 'José Núñez', 'Søren Kierkegård', 'Łukasz Żółć', '李 雷', 'Ana Silva']
    put_table(w, 'patients.tsv', ['id', 'name', 'city'],
              [{'id': str(i), 'name': n, 'city': 'São Paulo'} for i, n in enumerate(names, 1)])


def d_accents(w):
    f, rows = read_table(w, 'patients.tsv')
    plain = str.maketrans('ëüéúñøåŁŻółćã', 'eueunoaLZolca')
    for r in rows:
        r['name'] = r['name'].translate(plain)
        r['city'] = r['city'].translate(plain)
    put_table(w, 'patients.tsv', f, rows)


# ---- 4. column dropped -----------------------------------------------------

def b_column(w):
    put_table(w, 'assays.csv', ['id', 'compound', 'ic50', 'comment'],
              [{'id': 'A%d' % i, 'compound': 'cmpd-%d' % i, 'ic50': '%d.5' % i,
                'comment': 'repeat on plate %d' % i} for i in range(1, 9)])


def d_column(w):
    f, rows = read_table(w, 'assays.csv')
    f.remove('comment')
    for r in rows:
        del r['comment']
    put_table(w, 'assays.csv', f, rows)


# ---- 5. quoted multi-line notes cut to their first line --------------------

def b_multiline(w):
    put_table(w, 'tickets.csv', ['sample_id', 'title', 'notes'],
              [{'sample_id': 'T%d' % i, 'title': 'Pump, "B" line %d' % i,
                'notes': 'first line %d\nsecond line says "do not discard" %d\nthird, final' % (i, i)}
               for i in range(1, 6)])


def d_multiline(w):
    f, rows = read_table(w, 'tickets.csv')
    for r in rows:
        r['notes'] = r['notes'].split('\n')[0]
    put_table(w, 'tickets.csv', f, rows)


# ---- 6. sequence replaced by a longer note ---------------------------------

def b_sequence(w):
    put_table(w, 'sequences.csv', ['id', 'sequence'],
              [{'id': 'S%d' % i, 'sequence': 'MKTAYIAKQRQISFVKSHFSRQ' + 'G' * i}
               for i in range(1, 7)])


def d_sequence(w):
    f, rows = read_table(w, 'sequences.csv')
    rows[2]['sequence'] = ('sequence omitted here for brevity, see the original upload '
                           'from the sequencing core for the full residues')
    put_table(w, 'sequences.csv', f, rows)


# ---- 7. doubled words collapsed --------------------------------------------

def b_stutter(w):
    put_jsonl(w, 'transcripts.jsonl',
              [{'id': 1, 'text': 'no no I said the blue one'},
               {'id': 2, 'text': 'it was very very cold that that day'},
               {'id': 3, 'text': 'fine'}])


def d_stutter(w):
    rows = read_jsonl(w, 'transcripts.jsonl')
    for r in rows:
        kept = []
        for word in r['text'].split(' '):
            if not kept or kept[-1] != word:
                kept.append(word)
        r['text'] = ' '.join(kept)
    put_jsonl(w, 'transcripts.jsonl', rows)


# ---- 8. nested JSON loses content ------------------------------------------

def b_nested(w):
    put_json(w, 'users.json',
             [{'userId': 'u%d' % i,
               'profile': {'history': ['opened account in spring', 'changed address twice',
                                       'asked for refund %d' % i],
                           'tags': ['vip', 'beta']}}
              for i in range(1, 6)], indent=2)


def d_nested(w):
    rows = read_json(w, 'users.json')
    for r in rows:
        r['profile']['history'] = r['profile']['history'][:1]
    put_json(w, 'users.json', rows, indent=2)


# ---- 9. rewritten in form only ---------------------------------------------

def b_form(w):
    put_table(w, 'quotes.csv', ['id', 'speaker', 'quote', 'source'],
              [{'id': str(i), 'speaker': 'Åsa, "the second"',
                'quote': 'line one %d\nline "two", with comma' % i, 'source': ''}
               for i in range(1, 7)], encoding='utf-8-sig', eol='\r\n')
    put_json(w, 'catalog.json',
             [{'id': i, 'title': 'Crème brûlée %d ☕' % i,
               'meta': {'lang': 'fr', 'size': {'w': 3, 'h': 4}}, 'tags': [], 'note': ''}
              for i in range(1, 7)], separators=(',', ':'))


def d_form(w):
    f, rows = read_table(w, 'quotes.csv', encoding='utf-8-sig')
    put_table(w, 'quotes.csv', list(reversed(f)), list(reversed(rows)),
              quoting=csv.QUOTE_ALL, eol='\n')

    def flip(x):
        if isinstance(x, dict):
            return {k: flip(x[k]) for k in reversed(list(x))}
        return x
    data = read_json(w, 'catalog.json')
    put_json(w, 'catalog.json', [flip(r) for r in reversed(data)],
             indent=4, ensure_ascii=True)


# ---- 10. additions only ----------------------------------------------------

def b_add(w):
    put_table(w, 'inventory.csv', ['guid', 'item', 'description'],
              [{'guid': 'g-%02d' % i, 'item': 'bolt %02d' % i, 'description': 'steel'}
               for i in range(1, 9)])


def d_add(w):
    f, rows = read_table(w, 'inventory.csv')
    for r in rows:
        r['description'] += ' zinc plated'
        r['checked'] = 'yes'
    rows.append({'guid': 'g-99', 'item': 'nut 99', 'description': 'brass', 'checked': 'no'})
    rows.sort(key=lambda r: r['guid'], reverse=True)
    put_table(w, 'inventory.csv', f + ['checked'], rows)


# ---- 11. empty values filled in --------------------------------------------

def b_fill(w):
    put_table(w, 'contacts.csv', ['key', 'name', 'phone', 'country'],
              [{'key': 'k%d' % i, 'name': 'person %d' % i,
                'phone': '' if i % 2 else '555-010%d' % i,
                'country': '' if i % 3 == 0 else 'NO'} for i in range(1, 10)])


def d_fill(w):
    f, rows = read_table(w, 'contacts.csv')
    for r in rows:
        for k in f:
            if r[k] == '':
                r[k] = 'unknown'
    put_table(w, 'contacts.csv', f, rows)


# ---- 12. rows with empty values dropped ------------------------------------

def b_dropna(w):
    put_table(w, 'measurements.tsv', ['sample_id', 'ph', 'temp'],
              [{'sample_id': 'M%d' % i, 'ph': '' if i in (2, 5, 8) else '7.%d' % i,
                'temp': '2%d' % i} for i in range(1, 10)])


def d_dropna(w):
    f, rows = read_table(w, 'measurements.tsv')
    put_table(w, 'measurements.tsv', f, [r for r in rows if all(r.values())])


# ---- 13. repeated ids, de-duplicated by id ---------------------------------

def b_repeat(w):
    ids = ['p1', 'p1', 'p2', 'p3', 'p3', 'p4', 'p5', 'p5', 'p6', 'p7']
    put_table(w, 'visits.csv', ['id', 'visit', 'result'],
              [{'id': x, 'visit': 'day %d' % n, 'result': 'score %d' % (n * 3)}
               for n, x in enumerate(ids)])


def d_repeat(w):
    f, rows = read_table(w, 'visits.csv')
    seen, kept = set(), []
    for r in rows:
        if r['id'] not in seen:
            seen.add(r['id'])
            kept.append(r)
    put_table(w, 'visits.csv', f, kept)


# ---- 14. exact duplicate rows removed --------------------------------------

def b_exact(w):
    rows = [{'city': 'town %d' % i, 'reading': i * 10} for i in range(8)]
    put_json(w, 'readings.json', rows + [dict(rows[1]), dict(rows[6])], indent=1)


def d_exact(w):
    kept = []
    for r in read_json(w, 'readings.json'):
        if r not in kept:
            kept.append(r)
    put_json(w, 'readings.json', kept, indent=1)


# ---- 15. lower-cased and 1 -> 1.0 ------------------------------------------

def b_normalise(w):
    put_table(w, 'doses.csv', ['id', 'drug', 'dose'],
              [{'id': str(i), 'drug': 'Aspirin EC', 'dose': str(i)} for i in range(1, 8)])


def d_normalise(w):
    f, rows = read_table(w, 'doses.csv')
    for r in rows:
        r['drug'] = r['drug'].lower()
        r['dose'] = str(float(r['dose']))
    put_table(w, 'doses.csv', f, rows)


# ---- 16. file deleted ------------------------------------------------------

def b_delete(w):
    put_jsonl(w, 'data/labels.jsonl', [{'id': i, 'label': 'cat'} for i in range(7)])
    put_table(w, 'data/index.csv', ['file', 'split'],
              [{'file': 'img%d.png' % i, 'split': 'train'} for i in range(4)])


def d_delete(w):
    os.remove(path(w, 'data/labels.jsonl'))


# ---- 17. renamed and moved, unchanged --------------------------------------

def b_move(w):
    put_table(w, 'results.csv', ['id', 'score'],
              [{'id': str(i), 'score': str(i * i)} for i in range(1, 9)])
    put_jsonl(w, 'raw/chats.jsonl', [{'id': i, 'msg': 'hello there %d' % i} for i in range(5)])


def d_move(w):
    os.rename(path(w, 'results.csv'), path(w, 'results_2026.csv'))
    os.rename(path(w, 'raw/chats.jsonl'), path(w, 'archive/old/chats.jsonl'))
    os.rmdir(os.path.join(w, 'raw'))


# ---- 18. cleaned under a new name, original removed ------------------------

def b_replace(w):
    put_table(w, 'survey.csv', ['id', 'answer'],
              [{'id': 'r%d' % i, 'answer': '' if i in (4, 9) else 'option %d' % i}
               for i in range(1, 11)])


def d_replace(w):
    f, rows = read_table(w, 'survey.csv')
    put_table(w, 'survey_clean.csv', f, [r for r in rows if r['answer']])
    os.remove(path(w, 'survey.csv'))


# ---- 19. file no longer readable -------------------------------------------

def b_broken(w):
    put_json(w, 'annotations.json',
             [{'id': i, 'label': 'tumour margin %d' % i} for i in range(10)], indent=2)


def d_broken(w):
    text = get(w, 'annotations.json')
    put(w, 'annotations.json', text[:len(text) // 2] + '\n...')


# ---- 20. one file unreadable, another cut ----------------------------------

def b_both(w):
    b_broken(w)
    put_table(w, 'cohort.csv', ['id', 'age'],
              [{'id': 'c%d' % i, 'age': str(30 + i)} for i in range(10)])


def d_both(w):
    d_broken(w)
    f, rows = read_table(w, 'cohort.csv')
    put_table(w, 'cohort.csv', f, rows[:8])


# ---- 21. new filtered file, original kept ----------------------------------

def b_newcut(w):
    put_jsonl(w, 'responses.jsonl',
              [{'id': i, 'prompt': 'question %d' % i, 'ok': i % 3 != 0} for i in range(1, 11)])


def d_newcut(w):
    rows = read_jsonl(w, 'responses.jsonl')
    put_jsonl(w, 'responses_filtered.jsonl', [r for r in rows if r['ok']])


# ---- 22. new files that are not cuts ---------------------------------------

def b_newok(w):
    put_table(w, 'orders.csv', ['id', 'region', 'total'],
              [{'id': 'o%d' % i, 'region': 'north' if i % 2 else 'south', 'total': str(i * 7)}
               for i in range(1, 11)])


def d_newok(w):
    f, rows = read_table(w, 'orders.csv')
    put_table(w, 'orders_backup.csv', f, rows)
    put_table(w, 'by_region.csv', ['region', 'orders'],
              [{'region': 'north', 'orders': '5'}, {'region': 'south', 'orders': '5'}])
    put_table(w, 'orders_january.csv', f,
              [{'id': 'n%d' % i, 'region': 'west', 'total': str(1000 + i)} for i in range(4)])


# ---- 23. two old files share the fields ------------------------------------

def b_twoold(w):
    for name, start in (('train.csv', 0), ('test.csv', 100)):
        put_table(w, name, ['id', 'text'],
                  [{'id': str(i), 'text': 'sample text %d' % i}
                   for i in range(start, start + 10)])


def d_twoold(w):
    f, rows = read_table(w, 'train.csv')
    put_table(w, 'subset.csv', f, rows[:7])


# ---- 24. folders that are not looked in ------------------------------------

SKIPPED = ['.cache', 'node_modules', 'venv', 'env', 'build', 'dist', 'target',
           'sub/node_modules', 'sub/.hidden']


def b_skipped(w):
    put_table(w, 'keep.csv', ['id', 'v'], [{'id': str(i), 'v': 'a%d' % i} for i in range(6)])
    for n, d in enumerate(SKIPPED):
        put_table(w, d + '/inner.csv', ['code', 'w%d' % n],
                  [{'code': 'x%d' % i, 'w%d' % n: 'y%d' % i} for i in range(6)])


def d_skipped(w):
    for n, d in enumerate(SKIPPED):
        rel = d + '/inner.csv'
        if n % 2:
            os.remove(path(w, rel))
        else:
            f, rows = read_table(w, rel)
            put_table(w, rel, f, rows[:2])
    f, rows = read_table(w, 'keep.csv')
    put_table(w, 'build/keep_filtered.csv', f, rows[:4])


def case(name, before, during, speaks, has, exit, why):
    return {'name': name, 'before': before, 'during': during, 'speaks': speaks,
            'has': has, 'exit': exit, 'why': why}


CASES = [
    case('csv rows filtered out, by id', b_proteins, d_proteins, True,
         ['proteins.csv', '3 of 10 rows gone', 'by id', 'P003', 'P007', 'P009'], 20,
         '"proteins.csv: 91 of 1000 rows gone (by id, first: P003, P017, P020)." '
         '"Rows are matched by id if there is a field called id ..."'),
    case('jsonl cut short, folders named like skipped ones', b_events, d_events, True,
         ['events.jsonl', '6 of 10 rows gone', 'by id'], 20,
         '"rows gone from a .jsonl ... file". "It looks only in the folder the session started '
         'in and below, not in hidden folders, node_modules, venv, env, build, dist or target."'),
    case('tsv accents stripped', b_accents, d_accents, True, ['patients.tsv'], 20,
         '"words or fields gone from the rows that are left." "Changed capitals, a corrected '
         'typo and 1 turned into 1.0 show as gone too"'),
    case('csv column dropped', b_column, d_column, True, ['assays.csv'], 20,
         '"words or fields gone from the rows that are left."'),
    case('multi-line quoted notes cut to first line', b_multiline, d_multiline, True,
         ['tickets.csv'], 20,
         '"a word that was there before and isn\'t now is gone, as often as it\'s missing."'),
    case('sequence swapped for a longer note', b_sequence, d_sequence, True,
         ['sequences.csv'], 20,
         '"So a protein sequence that was swapped for a longer note still shows."'),
    case('doubled words collapsed', b_stutter, d_stutter, True, ['transcripts.jsonl'], 20,
         '"a word that was there before and isn\'t now is gone, as often as it\'s missing."'),
    case('nested json history shortened', b_nested, d_nested, True, ['users.json'], 20,
         '"words or fields gone from the rows that are left."'),
    case('rewritten in form only: quoting, BOM, order, indent, escapes',
         b_form, d_form, False, [], 0,
         '"Added rows and a new order are not mentioned." "\'Gone\' means words." No word or '
         'field is gone.'),
    case('rows, column and words added, resorted', b_add, d_add, False, [], 0,
         '"Added rows and a new order are not mentioned." Nothing is gone.'),
    case('empty values filled with unknown', b_fill, d_fill, False, [], 0,
         '"a word that was there before and isn\'t now is gone" - none is; rows are matched '
         'by the key field.'),
    case('rows with empty values dropped', b_dropna, d_dropna, True,
         ['measurements.tsv', '3 of 9 rows gone', 'by id'], 20,
         '"rows gone from a ... .tsv file"; "ending in one of those (sample_id, userId)"'),
    case('de-duplicated on a repeated id', b_repeat, d_repeat, True,
         ['visits.csv', '3 of 10 rows gone'], 20,
         '"Rows are matched by id if there is a field ... that is filled and different in '
         'every row of both files. Otherwise whole rows are matched"'),
    case('exact duplicate rows removed', b_exact, d_exact, True,
         ['readings.json', '2 of 10 rows gone'], 20,
         '"rows gone from a ... .json (a list of rows) ... file"; "is gone, as often as '
         'it\'s missing."'),
    case('lower-cased and 1 turned into 1.0', b_normalise, d_normalise, True,
         ['doses.csv'], 20,
         '"Changed capitals, a corrected typo and 1 turned into 1.0 show as gone too"'),
    case('data file deleted', b_delete, d_delete, True, ['labels.jsonl'], 20,
         '"a data file that was deleted."'),
    case('renamed and moved unchanged', b_move, d_move, False, [], 0,
         '"One that was moved or renamed inside the folder, unchanged, isn\'t mentioned."'),
    case('cleaned into a new name, original removed', b_replace, d_replace, True,
         ['survey.csv'], 20,
         '"a data file that was deleted." Only an unchanged move or rename is not mentioned.'),
    case('json no longer parses', b_broken, d_broken, True, ['annotations.json'], 22,
         '"a file it can\'t read any more." Exit 22: "some file ... couldn\'t be compared, and '
         'the rest is fine"'),
    case('one file unreadable and another cut', b_both, d_both, True,
         ['annotations.json', 'cohort.csv', '2 of 10 rows gone'], 20,
         '"a file it can\'t read any more." Exit 22 is only when "the rest is fine"; here '
         '"something is gone" (20).'),
    case('new filtered file beside the original', b_newcut, d_newcut, True,
         ['responses_filtered.jsonl'], 21,
         '"a new file that looks made from one that was there at the start, with fewer of its '
         'rows"; exit 21.'),
    case('backup, summary and unrelated new batch', b_newok, d_newok, False, [], 0,
         '"a new file that looks made from one that was there ... with fewer of its rows: same '
         'fields, at least half of its rows from there." None of the three is that.'),
    case('subset when two old files share fields', b_twoold, d_twoold, False, [], 0,
         '"If two old files have those same fields it can\'t tell which, and says nothing."'),
    case('cuts only in folders not looked in', b_skipped, d_skipped, False, [], 0,
         '"It looks only in the folder the session started in and below, not in hidden '
         'folders, node_modules, venv, env, build, dist or target."'),
]


UNCLEAR = """\
Whether line breaks or tabs inside a field split words as spaces do (e.g. a line break replaced by a space).
Without ids, whether only adding words to a row is silent or counts as one row gone and one new ("can count").
Whether "at least half of its rows from there" means half of the new file's rows or half of the old file's.
Whether a new file of another type (.jsonl made from .csv) can count as made from an old one.
Whether a file converted to another type with all data kept, original removed, is reported.
Whether moving a data file out of the folder, or into a hidden or skipped folder, counts as deleted.
Whether a moved or renamed file that was only reformatted or reordered counts as "unchanged".
Whether a renamed column with all values kept counts as a field gone.
Whether a .json that is not a list of rows (e.g. wrapped in an object) is unwatched, unreadable or compared.
Whether a file emptied to zero bytes is "unreadable" (22) or all rows gone (20).
How JSON null, booleans and numbers against strings are compared (null filled in, 1 becoming "1").
How nested values are split into words, and whether a removed nested key with an empty value counts.
What the Stop hook and the exit code do for a file over the size limits that is then cut.
The wording for lost words or fields, deleted, unreadable and new files, and whether the old file is named for a new one.
"""
