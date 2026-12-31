#!/usr/bin/env python3
"""Which instruction files did Claude Code load, and which of their @imports never arrived?

As a hook, for four events (see README.md):  python3 loaded.py
By hand, the newest session as a table:     python3 loaded.py --last
One session, by the id you gave it:         python3 loaded.py --session ID

InstructionsLoaded tells it what Claude Code really loaded. At the prompt, a tool call and the end of an answer it reads
those files again, looks for import lines, and says which ones Claude Code did not report, and which files came in though
they were only named in backticks or a code block: nothing while all is well, each problem once (LOADED_OK=1 makes it say one line then
too). The reports can come in after the prompt, so it holds its tongue until the last one is a second old.
--last and --session exit 0 if nothing is wrong, 20 if something is, 22 if there is no session to look at or a part of it can't be read.
"""
import json
import os
import re
import sys
import time
from pathlib import Path

HOME = Path(os.environ.get('CLAUDE_CONFIG_DIR') or Path.home() / '.claude') / 'loaded'
MARKS = [(b'\xff\xfe', 'utf-16-le', 'UTF-16'), (b'\xfe\xff', 'utf-16-be', 'UTF-16'), (b'\xef\xbb\xbf', 'utf-8', 'UTF-8')]
LOADED_ANYWAY = 'loaded all the same'
UNREAD = "I can't read"
SETTLED = float(os.environ.get('LOADED_SETTLED', 1))      # seconds since the last report
PATHLIKE = re.compile(r'^(~|\.{1,2})/|\.(md|mdc|txt|rst|adoc|ya?ml|json|toml|csv)$', re.I)      # no .js: npm names end so; no @/components: a path alias


def read(path):
    """(text, name of the encoding, size)"""
    raw = Path(path).read_bytes()
    for mark, codec, name in MARKS:
        if raw.startswith(mark):
            return raw[len(mark):].decode(codec, 'replace'), name, len(raw)
    if raw.count(0) > len(raw) / 4:      # letters with zeros between them, no mark
        return raw.decode('utf-16-le' if raw[1:2] == b'\0' else 'utf-16-be', 'replace'), 'UTF-16', len(raw)
    try:
        return raw.decode('utf-8'), 'UTF-8', len(raw)
    except UnicodeDecodeError:
        return raw.decode('utf-8', 'replace'), 'not UTF-8', len(raw)


SPAN = re.compile(r'(`+)(?!`)(.*?)(?<!`)\1(?!`)')
BLOCK = re.compile(r'^[ \t]*(>)?[ \t>]*(?:(?:[-*+]|\d+[.)])[ \t]+)*(```+|~~~+).*?(^[ \t>]*\2[`~]*[ \t]*$|\Z|(?(1)^(?![ \t]*>)|(?!)))', re.M | re.S)      # one in a quote ends with the quote

ITEM = re.compile(r'^ *(?:[-*+]|\d+[.)]) +', re.M)


def blocks(text):
    """(start, end) of each code block. One in a list item also ends where the item does: at a line that stands further left."""
    at = 0
    while m := BLOCK.search(text, at):
        opening, end = text[m.start():m.start(2)], m.end()
        above = opening if opening.strip() else text[:m.start()]
        items = [] if '>' in opening else [i for i in ITEM.finditer(above) if len(i[0]) <= len(opening)]
        further_left = r' {0,%d}(?=\S)' % (len(items[-1][0]) - 1) if items else ''
        inside = items and not re.search(r'\n[ \t]*\n' + further_left, above[items[-1].start():])      # else the list was over before the block
        left = inside and re.compile('^' + further_left, re.M).search(text, m.end(2), end)
        end = left.start() if left else end
        yield m.start(), end
        at = max(end, m.end(2))


def outside_blocks(text):
    out, at = '', 0
    for start, end in blocks(text):
        out, at = out + text[at:start], end
    return re.sub(r'<!--.*?-->', '', out + text[at:], flags=re.S)


def quoted(text, folder):
    """(name, path, where) for each @path in backticks or in a code block. Claude Code loads some of those: in a list item, with a space
    behind the path, and in a block in a > quote right under a list item."""
    code = [(span[2], 'backticks') for span in SPAN.finditer(outside_blocks(text))] + [(text[start:end], 'a code block') for start, end in blocks(text)]
    for inside, where in code:
        for m in re.finditer(r'(?<!\S)@((?:\\ |[^\s\0])+)', inside):
            name = m[1].replace('\\ ', ' ').split('#')[0]
            yield name, os.path.realpath(os.path.join(folder, os.path.expanduser(name))), where


def imports(text, folder):
    """(name, path, marks touching it) for each import. Code and HTML comments are skipped, as Claude Code does."""
    text = SPAN.sub('', outside_blocks(text))
    text = re.sub(r'^[ \t]*(>[ \t]*)+', ' ', text, flags=re.M)      # a quote
    for _ in range(3):      # a link counts by its text, and there can be an image in it
        text = re.sub(r'!?\[((?:[^\[\]\n]|\[[^\[\]\n]*\])*)\](\([^)\n]*\)|\[[^\]\n]*\])', r' \1 ', text)
    text = re.sub(r'</?[a-zA-Z][^<>@\n]*>', ' ', text)      # tags
    text = re.sub(r'\\[*_~!<>\[\]]', ' ', text)
    text = re.sub(r'^\s*\|.*', lambda m: m[0].replace('|', ' '), text, flags=re.M)      # table cells
    text = re.sub(r'(?<![^\s("\'\[])[*_~]+(?=@)', ' ', text)      # bold and the like
    for m in re.finditer(r'(^|\W)@((?:\\ |(?![,;/|+&]@|\]\()[^\s\0、，。；：）」》])+)', text, flags=re.M):
        before, raw, rest = m[1], m[2], text[m.end():].split('\n', 1)[0]      # there can be more on the line
        name = raw.replace('\\ ', ' ').split('#')[0].rstrip(',;:!?)*_~"\'|<>]').lstrip('"\'')
        name = name if PATHLIKE.search(name) else name.rstrip('.,;:!?)*_~"\'|<>]')
        whole = (name + rest).strip().strip('"\'')
        if rest and not PATHLIKE.search(name) and os.path.isfile(os.path.join(folder, whole)):
            name = whole      # a space without a backslash: Claude Code stops at it
        path = os.path.join(folder, os.path.expanduser(name))
        if os.path.isfile(path) or PATHLIKE.search(name) and (not before.strip() or before in '(['):      # "@someone" is not a file
            tail = '' if '#' in raw else re.search(r'[.,;:!?)*_~"\'|<>\]]*$', raw)[0] + rest[:1].strip()
            if name.endswith('.md'):      # these don't stop it since 2.1.339
                tail = tail.strip('.,;:!?)]')
            yield name, os.path.realpath(path), before.strip() + tail


def shut(path):
    """why it can't be read, or '' if it can or isn't there"""
    try:
        if not os.path.isdir(path):
            open(path, 'rb').close()
    except (FileNotFoundError, NotADirectoryError):
        return ''
    except OSError as e:
        return e.strerror or str(e)
    return ''


def reason(name, target, marks, folder):
    if shut(target):
        return f"{UNREAD} it either: {shut(target)}"
    if not os.path.isfile(target):
        here = name.startswith('/') and os.path.isfile(os.path.join(folder, name.lstrip('/')))
        return 'there is no such file' + (f'; without the first / it is the one in {folder}' if here else '')
    if name.endswith(('.mdc', '.markdown')):
        return 'the file exists, but Claude Code does not import that ending: try .md'
    return 'the file exists' + (f'; try a space between the path and the {marks} beside it' if marks else '')


def empty(path):      # Claude Code doesn't report those, and nothing is lost
    return os.path.isfile(path) and not shut(path) and not read(path)[0].strip()


def rows(log):
    """({file: why}, [what is wrong with the record itself])"""
    seen, broken = {}, 0
    try:
        lines = log.read_text(encoding='utf-8', errors='replace').splitlines()
    except OSError as e:
        return {}, [f'{UNREAD} {log}: {e.strerror}']
    for line in lines:
        try:
            r = json.loads(line)
            seen[os.path.realpath(r['file'])] = r['why']
        except (ValueError, KeyError, TypeError):
            broken += 1
    return seen, [f'{UNREAD} {broken} of the {len(lines)} lines in {log}, so a file may have loaded that is not in this list'] if broken else []


def look(seen):
    """[(file, why, encoding, size, imports named, [problems])]"""
    out, meant, mentioned = [], set(), []
    for path, why in seen.items():
        try:
            text, encoding, size = read(path)
        except OSError as e:
            out.append((path, why, '?', 0, 0, [f'{UNREAD} {path} now, though it was loaded, so I don\'t know what it imports: {e.strerror}']))
            continue
        wanted, bad = list(imports(text, os.path.dirname(path))), []
        meant.update(target for _, target, _ in wanted)
        mentioned += [(bad, path, *q) for q in quoted(text, os.path.dirname(path))]
        if encoding == 'UTF-16':
            bad.append(f'{path} is saved as UTF-16, so it arrives with a zero between the letters')
        if encoding == 'not UTF-8':
            bad.append(f'{path} is not valid UTF-8 (saved as Latin-1 or Windows-1252?), so its accented letters arrive broken')
        for name, target, marks in wanted:
            if target not in seen and not empty(target):
                bad.append(f'{path} imports @{name}, and it was not loaded ({reason(name, target, marks, os.path.dirname(path))})')
        out.append((path, why, encoding, size, len(wanted), bad))
    for bad, path, name, target, where in mentioned:
        if seen.get(target) == 'include' and target not in meant:
            cure = 'leave out the @' if where == 'a code block' else 'end the backticks right behind the path, or leave out the @'
            bad.append(f'{path} only names @{name} in {where}, and it was {LOADED_ANYWAY}: {cure}')
    return out


def unreported(cwd):
    there = [p for p in (HOME.parent / 'CLAUDE.md', Path(cwd) / 'CLAUDE.md') if p.is_file()]
    return [f'{p} exists, but Claude Code did not report loading it' for p in there]


def hook(data):
    HOME.mkdir(parents=True, exist_ok=True)
    log = HOME / (re.sub(r'[^\w-]', '_', data['session_id']) + '.jsonl')
    event = data['hook_event_name']
    if event == 'InstructionsLoaded':
        with open(log, 'a', encoding='utf-8') as f:
            f.write(json.dumps({'file': data['file_path'], 'why': data.get('load_reason', '?')}) + '\n')
        return
    start = log.with_suffix('.start')
    if not start.exists():
        start.write_text(data.get('cwd', '.'), encoding='utf-8')
    if event != 'Stop' and time.time() - (log if log.exists() else start).stat().st_mtime < SETTLED:
        return
    seen, broken = rows(log) if log.exists() else ({}, [])
    table = look(seen)
    bad = broken + [b for row in table for b in row[5]] if log.exists() else unreported(data.get('cwd', '.'))
    said = log.with_suffix('.said')
    old = said.read_text(encoding='utf-8').splitlines() if said.exists() else []
    new = [b for b in bad if b not in old]
    if not bad and not old and os.environ.get('LOADED_OK'):      # so that silence can only mean the hook didn't run
        fine = f'Instruction files: {len(table)} loaded, {sum(row[4] for row in table)} imports named, none missing.'
        said.write_text(fine, encoding='utf-8')
        print(json.dumps({'systemMessage': fine}))
    if new:
        said.write_text('\n'.join(old + new), encoding='utf-8')
        wrong, unread = [b for b in new if not b.startswith(UNREAD)], [b for b in new if b.startswith(UNREAD)]
        text = '\n'.join(head + '\n- ' + '\n- '.join(some) for head, some in (
            ('Instruction files that did not arrive as written:', wrong), ('Instruction files I could not check:', unread)) if some)
        out = {'systemMessage': text}
        if event != 'Stop':      # there it would make the model go on
            out['hookSpecificOutput'] = {'hookEventName': event, 'additionalContext': text + '\nTell the user about this before you rely on those files.'}
        print(json.dumps(out))


def show(session=None):
    if shut(HOME) or HOME.is_dir() and not os.access(HOME, os.R_OK | os.X_OK):
        print(f'UNREAD {UNREAD} the folder with my records, {HOME}')
        return 22
    logs = sorted(HOME.glob(f'{session or "*"}.jsonl'), key=lambda p: p.stat().st_mtime) if HOME.is_dir() else []
    start = HOME / f'{session}.start'
    if not logs and not start.exists():
        print(f'no {"record of session " + session if session else "session recorded"} in {HOME}; is the hook installed?')
        return 22
    seen, broken = rows(logs[-1]) if logs else ({}, [])
    table = look(seen)
    when = time.strftime('%Y-%m-%d %H:%M', time.localtime((logs[-1] if logs else start).stat().st_mtime))
    print(f'session {logs[-1].stem if logs else session}, {when}: {len(table)} files loaded')
    for path, why, encoding, size, wanted, bad in table:
        print(f'{size:>8} bytes  {encoding:6}  {wanted} imports named  {why:16} {path}')
    bad = broken + [b for row in table for b in row[5]]
    if logs and not start.exists(): start = logs[-1].with_suffix('.start')
    if not seen and not broken and start.exists(): bad = unreported(start.read_text(encoding='utf-8'))      # an empty record is no record
    for path, *_ in table:      # nothing is lost, but without this line it looks the same as not checked
        if os.path.isfile(path) and not shut(path):
            for name, target, _ in imports(read(path)[0], os.path.dirname(path)):
                if empty(target):
                    print(f'EMPTY {path} imports @{name}, and that file is empty or blank')
    for b in bad:
        print(('UNREAD ' if b.startswith(UNREAD) else 'EXTRA ' if LOADED_ANYWAY in b else 'MISSING ') + b)
    return 20 if any(not b.startswith(UNREAD) for b in bad) else 22 if bad else 0


if __name__ == '__main__':
    for s in (sys.stdin, sys.stdout, sys.stderr):      # Windows has another default, Claude Code writes UTF-8
        s.reconfigure(encoding='utf-8', errors='surrogateescape' if s is sys.stdin else 'backslashreplace')      # half a character can't be printed
    if sys.argv[1:] == ['--last']:
        sys.exit(show())
    if len(sys.argv) == 3 and sys.argv[1] == '--session' and re.fullmatch(r'[\w-]+', sys.argv[2]):
        sys.exit(show(sys.argv[2]))
    if sys.argv[1:] or sys.stdin.isatty():
        print(__doc__.strip())
        sys.exit(2)
    hook(json.load(sys.stdin))
