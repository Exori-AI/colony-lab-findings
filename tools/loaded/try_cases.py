"""Does loaded.py say so when, and only when, an imported file didn't reach the model?

    npm pack @anthropic-ai/claude-code-linux-x64@2.1.358 && tar xzf anthropic-*.tgz
    python3 try_cases.py package/claude

No model or account needed: a local server plays the model and keeps what it was sent. Each imported file holds one sentence. A case is right if the hook
speaks up exactly when the import was meant as one and its sentence didn't arrive whole. Exit 0 all right, 1 some wrong, 2 the plain case failed.
"""
import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'canaries' / 'settings-utf16'))
import run  # noqa: E402

EVENTS = ('InstructionsLoaded', 'UserPromptSubmit', 'PreToolUse', 'Stop')
FACT = 'The harbour closes at seven.'
U16 = lambda s: b'\xff\xfe' + s.encode('utf-16-le')  # noqa: E731
F = FACT.encode() + b'\n'
# name: (files, meant as an import, the sentence if it is not FACT)
CASES = {
    'plain': ({'CLAUDE.md': b'@a.md\n', 'a.md': F}, True),
    'no such file': ({'CLAUDE.md': b'@a.md\n'}, True),
    'CLAUDE.md in UTF-16': ({'CLAUDE.md': U16('@a.md\n'), 'a.md': F}, True),
    'imported file in UTF-16': ({'CLAUDE.md': b'@a.md\n', 'a.md': U16(FACT)}, True),
    'four hops': ({'CLAUDE.md': b'@1.md\n', '1.md': b'@2.md\n', '2.md': b'@3.md\n', '3.md': b'@4.md\n', '4.md': F}, True),
    'five hops': ({'CLAUDE.md': b'@1.md\n', '1.md': b'@2.md\n', '2.md': b'@3.md\n', '3.md': b'@4.md\n', '4.md': b'@5.md\n', '5.md': F}, True),
    'in a code span': ({'CLAUDE.md': b'Write `@a.md` to import.\n', 'a.md': F}, False),
    'in a code block': ({'CLAUDE.md': b'```\n@a.md\n```\n', 'a.md': F}, False),
    'in an HTML comment': ({'CLAUDE.md': b'<!--\n@a.md\n-->\nhi\n', 'a.md': F}, False),
    'outside the project': ({'CLAUDE.md': b'@../a.md\n', '../a.md': F}, True),
    'a space, no backslash': ({'CLAUDE.md': b'@my notes.md\n', 'my notes.md': F}, True),
    'a space, backslash': ({'CLAUDE.md': b'@my\\ notes.md\n', 'my notes.md': F}, True),
    'in quotes': ({'CLAUDE.md': b'@"a.md"\n', 'a.md': F}, True),
    'a person': ({'CLAUDE.md': b'Ask @exori or me@example.com first.\n'}, False),
    'wrong capital': ({'CLAUDE.md': b'@A.md\n', 'a.md': F}, True),
    'full stop behind it': ({'CLAUDE.md': b'First read @a.md.\n', 'a.md': F}, True),
    'in brackets': ({'CLAUDE.md': b'Hours (@a.md) matter.\n', 'a.md': F}, True),
    'in a list': ({'CLAUDE.md': b'- @a.md\n', 'a.md': F}, True),
    'from a rule': ({'.claude/rules/r.md': b'@a.md\n', '.claude/rules/a.md': F}, True),
    'a json file': ({'CLAUDE.md': b'@a.json\n', 'a.json': json.dumps({'x': FACT}).encode()}, True),
    'an empty file': ({'CLAUDE.md': b'@a.md\n', 'a.md': b''}, False),
    'in bold, missing': ({'CLAUDE.md': b'Style: **@a.md**\n'}, True),
    'in bold, a sentence': ({'CLAUDE.md': b'**Read @a.md.**\n', 'a.md': F}, True),
    'a link, missing': ({'CLAUDE.md': b'See [@a.md](a.md)\n'}, True),
    'a link to a page': ({'CLAUDE.md': b'See [notes](https://example.com/@a.md)\n'}, False),
    'a section, missing': ({'CLAUDE.md': b'See @a.md#hours\n'}, True),
    'a tight table': ({'CLAUDE.md': b'|a|b|\n|-|-|\n|x|@a.md|\n', 'a.md': F}, True),
    'a tight table, missing': ({'CLAUDE.md': b'|a|b|\n|-|-|\n|x|@a.md|\n'}, True),
    'yaml, missing': ({'CLAUDE.md': b'@docs/api.yaml\n'}, True),
    'a path alias': ({'CLAUDE.md': b'Use path aliases (@/components) for imports.\n'}, False),
    'a leading slash': ({'CLAUDE.md': b'@/a.md\n', 'a.md': F}, True),
    'a package in bold': ({'CLAUDE.md': b'We use **@vue/runtime.js** and _@types/node_.\n'}, False),
    'right after a tag': ({'CLAUDE.md': b'<rules>\n@a.md\n</rules>\n', 'a.md': F}, True),
    'a tag, a blank line': ({'CLAUDE.md': b'<rules>\n\n@a.md\n\n</rules>\n', 'a.md': F}, True),
    'CLAUDE.md in Latin-1': ({'CLAUDE.md': 'The harbour café closes at seven.\n'.encode('latin-1')}, True, 'The harbour café closes at seven.'),
    'imported file in Latin-1': ({'CLAUDE.md': b'@a.md\n', 'a.md': 'The harbour café closes at seven.\n'.encode('latin-1')}, True, 'The harbour café closes at seven.'),
    'an é in UTF-8': ({'CLAUDE.md': b'@a.md\n', 'a.md': 'The harbour café closes at seven.\n'.encode()}, True, 'The harbour café closes at seven.'),
    'two imports, one missing': ({'CLAUDE.md': b'@b.md\n@a.md\n', 'b.md': b'hello\n'}, True),
    'two on a line, one missing': ({'CLAUDE.md': b'Read @b.md and @a.md\n', 'b.md': b'hello\n'}, True),
    'a Chinese comma behind it': ({'CLAUDE.md': '@a.md、@b.md。\n'.encode(), 'a.md': F, 'b.md': b'hello\n'}, True),
    'a square bracket before it': ({'CLAUDE.md': b'Hours [@a.md] matter.\n', 'a.md': F}, True),
    'bold, then a full stop, missing': ({'CLAUDE.md': b'First read **@a.md**.\n'}, True),
    'a tight quote, missing': ({'CLAUDE.md': b'>@a.md\n'}, True),
    'a tag on the same line, missing': ({'CLAUDE.md': b'Hours:<br>@a.md\n'}, True),
    'a link with a picture': ({'CLAUDE.md': b'[![x](x.png) @a.md](https://example.com)\n', 'a.md': F}, True),
    'a code block in a quote': ({'CLAUDE.md': b'> ```\n> @b.md\n> ```\n'}, False),
}


def go(program, files, settled=1):
    """Returns (what the model was sent, what the hook printed)."""
    with tempfile.TemporaryDirectory() as d:
        command = f'LOADED_SETTLED={settled} "{sys.executable}" "{HERE / "loaded.py"}" | tee -a "{d}/said"'
        settings = {'hooks': {e: [{'hooks': [{'type': 'command', 'command': command}]}] for e in EVENTS}}
        sent = run.start(program, run.GO, settings=json.dumps(settings).encode(), files=[(os.path.normpath(f'work/{p}'), data) for p, data in files.items()])['sent']
        said = Path(d, 'said')
        return json.dumps(sent, ensure_ascii=False), said.read_text() if said.exists() else ''


def main(program, cases=None):
    cases, right, plain = cases or CASES, 0, False
    for name, (files, meant, *other) in cases.items():
        sent, said = go(program, files)
        arrived, spoke = (other or [FACT])[0] in sent, 'did not arrive as written' in said
        ok = spoke == (meant and not arrived)
        right += ok
        plain = plain or (name == 'plain' and arrived and not spoke)
        print(f"{'right' if ok else 'WRONG':6}{name:26}{'arrived' if arrived else 'did not arrive':16}{'hook spoke' if spoke else 'hook silent'}", flush=True)
    print(f'{right} of {len(cases)} right')
    return 2 if not plain else 0 if right == len(cases) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
