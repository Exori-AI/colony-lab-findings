"""Would Gemini CLI's own decoder fix a GEMINI.md saved as UTF-16?  python3 gemini_fix.py <node_modules/@google/gemini-cli>

Runs the package as released, and a copy in which the three plain reads of GEMINI.md and its imports call readFileWithEncoding, which
the package already has. No account needed, see run_others.py. Needs about 150 MB in /var/tmp for the copy.
"""
import re
import shutil
import sys
import tempfile
from pathlib import Path

import run_others
from run import ENCODE, SENTENCE

IMPORTS = re.compile(r'await fs\d+\.readFile\(fullPath, "utf-8"\);(?=\s+(?:await processFlat\(|const newImportState = ))')
MEMORY = re.compile(r'await fs\d+\.readFile\(filePath, "utf-8"\);(?=\s+const processedResult = await processImports\()')


def patch(package):
    changed = {}
    for f in sorted(Path(package, 'bundle').glob('*.js')):
        text = f.read_text()
        text, a = IMPORTS.subn('await readFileWithEncoding(fullPath);', text)
        text, b = MEMORY.subn('await readFileWithEncoding(filePath);', text)
        if a or b:
            assert 'async function readFileWithEncoding(' in text
            f.write_text(text)
            changed[f.name] = (a, b)
    return changed


def sent(program, main, imported=None):
    write = run_others.Path.write_bytes
    def both(path, data):  # start() writes GEMINI.md; put hours.md next to it
        if path.name == 'GEMINI.md' and imported is not None:
            write(path.parent / 'hours.md', imported)
        return write(path, data)
    run_others.Path.write_bytes = both
    try:
        return run_others.state(run_others.start('gemini', program, main)[0])
    finally:
        run_others.Path.write_bytes = write


def main(package):
    with tempfile.TemporaryDirectory(dir='/var/tmp') as d:
        copy = Path(d, 'node_modules/@google/gemini-cli')
        shutil.copytree(package, copy)
        changed = patch(copy)
        print('reads changed per bundle file (imports, GEMINI.md):', changed, flush=True)
        for name, p in (('as released', Path(package)), ('changed', copy)):
            program = Path(d, name.replace(' ', '-'))
            program.write_text(f'#!/bin/sh\nexec node "{(p / "bundle/gemini.js").resolve()}" "$@"\n')
            program.chmod(0o755)
            print(f"\n{name:24}{'in GEMINI.md':26}in a file it imports", flush=True)
            for enc, f in ENCODE.items():
                data = f(SENTENCE + '\n')
                a = [sent(program, data) for _ in range(2)]
                b = [sent(program, b'@hours.md\n', data) for _ in range(2)]
                print(f"{enc:24}{', '.join(a):26}{', '.join(b)}", flush=True)


if __name__ == '__main__':
    main(sys.argv[1])
