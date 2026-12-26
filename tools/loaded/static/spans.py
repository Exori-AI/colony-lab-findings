"""Does an import in backticks stay out?  python3 static/spans.py <claude binary>

deadweight's list says a code span inside a list item is read all the same. Same reading as lines.py, each line twice.
Only the middle column counts here. lines.py calls a line right when the file arrived or the hook named it, and here the hook should stay silent.
"""
import sys

import lines

lines.LINES = [
    'Read @a.md now',
    '`@a.md`',
    'Run `cat @a.md` first',
    '- `@a.md`',
    '- Run `cat @a.md` first',
    '- Run `cat @a.md now` first',
    '- `see @a.md now`',
    '1. Run `cat @a.md now` first',
    '- [ ] Run `cat @a.md now` first',
    '- `cat @c.txt now`',
    'Never `git add @a.md --force`',
    '- Never `git add @a.md --force`',
    '- ``see @a.md now``',
    '- `@a.md now`',
    '- a\n\n  `see @a.md now`',
    '> `see @a.md now`',
    '| a |\n|---|\n| `cat @a.md now` |',
    '- a\n\n  ```\n  cat @a.md now\n  ```',
    '```\n- cat @a.md now\n```',
    '- <!-- see @a.md now --> b',
    '<!-- see @a.md now -->',
]

if __name__ == '__main__':
    sys.exit(lines.main(sys.argv[1]))
