"""How often does a public CLAUDE.md import a file that never arrives?

    python3 survey/survey.py collect <folder>              # GitHub: up to 1,000 CLAUDE.md files, and each repo's list of files
    python3 survey/survey.py run <folder> <claude binary>  # the ones with an @ outside code go through Claude Code, loaded.py as a hook
    python3 survey/survey.py count <folder>

collect takes the first 100 hits of code search in each of ten size ranges: a CLAUDE.md at the top of a repo, no forks, one per owner, no text
twice. It keeps the names of the repos in <folder>; the counts leave them out.
run puts the real CLAUDE.md in an empty folder. Each file it imports is replaced by one sentence, and a local server that plays the model says
which sentences came. An import counts if it stands outside code and comments and the repo has a file of that name.
GITHUB_API sets another address for the API, GITHUB_TOKEN a token (code search needs one).
"""
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import try_cases  # noqa: E402

API = os.environ.get('GITHUB_API', 'https://api.github.com')
SIZES = [300, 600, 1200, 2000, 3200, 5000, 8000, 12000, 20000, 35000]      # bytes; each range is 3% wide
FACT = 'The harbour of town {} closes at seven.'


def get(path):
    head = {'User-Agent': 'colony-lab-findings survey', 'Accept': 'application/vnd.github+json'}
    if os.environ.get('GITHUB_TOKEN'):
        head['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    with urllib.request.urlopen(urllib.request.Request(API + path, headers=head), timeout=40) as r:
        return json.load(r)


def outside_code(text):
    """The same three steps as in loaded.py."""
    text = re.sub(r'^ {0,3}(```+|~~~+).*?(^ {0,3}\1|\Z)', '', text, flags=re.M | re.S)
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    return re.sub(r'(`+)(?!`).*?(?<!`)\1(?!`)', '', text)


def targets(text, files):
    """{path: [the character before the @, the one after the path]} for each @ followed by the name of a file in the repo, longest name first."""
    found = {}
    for m in re.finditer(r'(?<!\w)@', text):      # not me@example.com
        rest = text[m.end():].split('\n', 1)[0][:300]
        for end in range(len(rest), 0, -1):
            name = rest[:end].replace('\\ ', ' ')
            if not name.startswith('/') and not name.endswith(('/', ' ')) and os.path.normpath(name) in files:
                found.setdefault(os.path.normpath(name), []).append([text[max(0, m.start() - 1):m.start()], rest[end:end + 1]])
                break
    return found


def collect(folder):
    folder.mkdir(parents=True, exist_ok=True)
    picked, owners, texts = [], set(), set()
    for low in SIZES:
        q = urllib.parse.quote(f'filename:CLAUDE.md path:/ size:{low}..{int(low * 1.03)}')
        try:
            hits = get(f'/search/code?q={q}&per_page=100')
        except urllib.error.HTTPError as e:
            print('search failed:', low, e.code, flush=True)
            continue
        for i in hits['items']:
            repo = i['repository']
            if i['path'] != 'CLAUDE.md' or repo['fork'] or repo['owner']['login'] in owners or i['sha'] in texts:
                continue
            owners.add(repo['owner']['login'])
            texts.add(i['sha'])
            picked.append({'repo': repo['full_name'], 'sha': i['sha'], 'size': low})
        print(low, 'bytes:', hits['total_count'], 'in all,', len(hits['items']), 'seen,', len(picked), 'picked so far', flush=True)

    def fill(one):
        try:
            one['raw'] = get(f"/repos/{one['repo']}/git/blobs/{one['sha']}")['content']
            text = outside_code(base64.b64decode(one['raw']).decode('utf-8', 'replace'))
            if re.search(r'@\S', text):
                tree = get(f"/repos/{one['repo']}/git/trees/HEAD?recursive=1")
                one['cut'] = tree['truncated']
                one['targets'] = targets(text, {t['path'] for t in tree['tree'] if t['type'] == 'blob'})
        except Exception as e:
            one['failed'] = f'{type(e).__name__} {e}'[:200]
        return one

    with ThreadPoolExecutor(4) as pool, open(folder / 'files.jsonl', 'w') as out:
        for one in pool.map(fill, picked):
            out.write(json.dumps(one) + '\n')
    print('collected', flush=True)


def run(folder, program):
    todo = [o for o in map(json.loads, open(folder / 'files.jsonl')) if 'targets' in o and not o['cut']]

    def one(o):
        there = {p: FACT.format(p).encode() + b'\n' for p in o['targets'] if p != 'CLAUDE.md'}
        try:
            sent, said = try_cases.go(program, {'CLAUDE.md': base64.b64decode(o['raw']), **there})
        except Exception as e:
            return {**o, 'failed': type(e).__name__}
        return {**o, 'came': {p: FACT.format(p) in sent for p in there}, 'said': said}

    with ThreadPoolExecutor(4) as pool, open(folder / 'runs.jsonl', 'w') as out:
        for o in pool.map(one, todo):
            out.write(json.dumps(o) + '\n')
            out.flush()
    print('ran', len(todo), flush=True)


def not_utf8(o):
    try:
        base64.b64decode(o['raw']).decode('utf-8')
    except UnicodeDecodeError:
        return True


def count(folder):
    files = [json.loads(l) for l in open(folder / 'files.jsonl')]
    read = [o for o in files if 'failed' not in o and not o.get('cut')]
    runs = [json.loads(l) for l in open(folder / 'runs.jsonl')]
    ran = [o for o in runs if 'came' in o]
    print(f'{len(files)} files picked, {len(read)} read, {sum(map(bool, map(not_utf8, read)))} of them not UTF-8')
    print(f'{len(runs)} have an @ outside code, {len(ran)} of those ran')
    with_import = [o for o in ran if o['came']]
    every = [(o, p, here) for o in with_import for p, here in o['came'].items()]
    lost = [(o, p) for o, p, here in every if not here]
    print(f'{len(with_import)} import a file of the repo, {len(every)} imports')
    print(f'lost: {len(lost)} imports in {len({o["repo"] for o, _ in lost})} files')
    for (ending, marks), n in Counter((os.path.splitext(p)[1] or 'no ending', str(o['targets'][p])) for o, p in lost).most_common():
        print(f'  {n} x {ending}, [before, after]: {marks}')
    gone = [o for o in ran if 'there is no such file' in o['said']]
    print(f'{len(gone)} files import something the repo does not have (loaded.py says so)')
    wrong = [(o, p, here) for o, p, here in every if here == (f'imports @{p}' in o['said'])]
    print(f'loaded.py was right about {len(every) - len(wrong)} of the {len(every)}; wrongly silent on {sum(not h for _, _, h in wrong)}, wrongly spoke on {sum(h for _, _, h in wrong)}')


if __name__ == '__main__':
    what, folder = sys.argv[1], Path(sys.argv[2])
    run(folder, sys.argv[3]) if what == 'run' else collect(folder) if what == 'collect' else count(folder)
