"""Where does the warning show up in a script (`claude -p`)?

    python3 shown.py package/claude

One CLAUDE.md with two lost imports, each output format twice, a local server in place of the model. After each run it asks loaded.py --last.
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

import try_cases

FILES = [('work/CLAUDE.md', b'@/README.md\n@README.md and @b.md\n'), ('work/README.md', b'hi there\n')]
SAID = 'did not arrive as written'
FORMATS = {'plain': [], 'json': ['--output-format', 'json'], 'stream-json': ['--output-format', 'stream-json', '--verbose']}


def main(program):
    # the settings block from the README, as a reader would paste it
    block = re.search(r'```json\n(.*?)```', (try_cases.HERE / 'README.md').read_text(), re.S)[1]
    for name, extra in FORMATS.items():
        for _ in range(2):
            with tempfile.TemporaryDirectory() as d:
                shutil.copy(try_cases.HERE / 'loaded.py', d)
                settings = json.loads(block.replace('/path/to', d))
                settings['hooks']['SessionEnd'] = [{'hooks': [{'type': 'command', 'command': f'python3 {d}/loaded.py --last > {d}/last; echo "exit $?" >> {d}/last'}]}]
                o = try_cases.run.start(program, try_cases.run.GO + extra, settings=json.dumps(settings).encode(), files=FILES)
                last = Path(d, 'last').read_text()
            where = {'stdout': SAID in str(o['out']), 'stderr': SAID in str(o['err']), 'the model': SAID in o['sent']}
            print(f"{name:12} shown in: {', '.join(k for k, v in where.items() if v) or 'nothing':10} --last: {last.count('MISSING')} missing, {last.split(chr(10))[-2]}")


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
