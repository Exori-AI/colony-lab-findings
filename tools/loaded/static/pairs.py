"""Marks that Markdown takes away before Claude Code looks for the import.  python3 static/pairs.py <claude binary>

cbragard (deadweight) pointed out that `*`, `[` and `>` don't stop an import when they are part of bold, a link or a quote. marks.py only tried them
unpaired. Same reading as lines.py: "in" means the file's sentence was sent, "named" is what loaded.py said was lost. Exit codes as in lines.py.
"""
import sys

import lines

lines.LINES = [
    'Read @a.md and @b.md',
    '**@a.md**',
    '*@a.md*',
    '***@a.md***',
    '__@a.md__',
    '_@a.md_',
    '~~@a.md~~',
    '[@a.md](https://example.com)',
    '[@a.md][1]',
    '[@a.md][1]\n\n[1]: https://example.com',
    '[@a.md][]\n\n[@a.md]: https://example.com',
    '[@a.md]',
    '![@a.md](https://example.com/x.png)',
    '> @a.md',
    '**@c.txt**',
    '[@c.txt](https://example.com)',
    '**@c.txt.**',
    '|@a.md|',
    '**@a.md',
    '@a.md**',
]

if __name__ == '__main__':
    sys.exit(lines.main(sys.argv[1]))
