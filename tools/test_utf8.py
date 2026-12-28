"""python3 test_utf8.py: do cutwatch, loaded and blindcheck work with names and words outside English? Claude Code writes UTF-8, but Python on Windows reads and prints in another encoding unless told. Exit 0 if all are right."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
NAME = 'José 東京'

def run(tool, *args, event=None, cwd, **env):
    r = subprocess.run([sys.executable, os.path.join(HERE, tool), *args], input=json.dumps(event, ensure_ascii=False).encode() if event else b'', capture_output=True,
                       cwd=cwd, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', **env})
    out = r.stdout.decode('utf-8', 'replace')
    try: out = json.loads(out)['systemMessage']
    except ValueError: pass
    return r.returncode, out + r.stderr.decode('utf-8', 'replace')[-300:]

def cutwatch(d):
    w = os.path.join(d, NAME); os.mkdir(w); p = os.path.join(w, 'orte.jsonl')
    rows = [json.dumps({'id': f'{NAME} {i}', 'n': i}, ensure_ascii=False) + '\n' for i in range(9)]
    open(p, 'w', encoding='utf-8').writelines(rows)
    ev = lambda name: run('cutcheck/cutwatch.py', event={'session_id': 's1', 'hook_event_name': name, 'cwd': w}, cwd=d, CUTWATCH_DIR=os.path.join(d, 'store'))[1]
    ev('SessionStart'); open(p, 'w', encoding='utf-8').writelines(rows[2:])
    return ev('Stop'), run('cutcheck/cutwatch.py', '--session', 's1', cwd=d, CUTWATCH_DIR=os.path.join(d, 'store'))

def loaded(d):
    w = os.path.join(d, NAME); os.mkdir(w); p = os.path.join(w, 'CLAUDE.md'); open(p, 'w', encoding='utf-8').write('@gone.md\n')
    ev = lambda name, **k: run('loaded/loaded.py', event={'session_id': 's1', 'hook_event_name': name, 'cwd': w, **k}, cwd=d, CLAUDE_CONFIG_DIR=os.path.join(d, 'config'))[1]
    ev('InstructionsLoaded', file_path=p, load_reason='session_start')
    return ev('Stop'), run('loaded/loaded.py', '--last', cwd=d, CLAUDE_CONFIG_DIR=os.path.join(d, 'config'))

def blindcheck(d):
    s = os.path.join(d, 'projects', 'x', 's1', 'subagents'); os.makedirs(s); open(os.path.join(d, 'projects', 'x', 's1.jsonl'), 'w').close()
    with open(os.path.join(s, 'agent-1.jsonl'), 'w', encoding='utf-8') as f:
        for x in ({'type': 'attachment', 'attachment': {'type': 'environment'}}, {'type': 'user', 'message': {'content': f'Look at the café in {NAME}'}},
                  {'type': 'assistant', 'message': {'content': [{'type': 'tool_use', 'id': 't', 'name': 'Read', 'input': {'file_path': f'/{NAME}/a.md'}}, {'type': 'text', 'text': 'done'}]}}):
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
    return run('blindcheck/blindcheck.py', '--session', 's1', '--word', 'café', cwd=d, CLAUDE_CONFIG_DIR=d)

def line_separator(d):      # U+2028 is a line break to Python's splitlines, but not to Claude Code
    s = os.path.join(d, 'projects', 'x', 's1', 'subagents')
    with open(os.path.join(s, 'agent-1.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'type': 'user', 'message': {'content': 'one\u2028two'}}, ensure_ascii=False) + '\n')
    return run('blindcheck/blindcheck.py', '--session', 's1', '--word', 'three', cwd=d, CLAUDE_CONFIG_DIR=d)

def half(d):      # half a character, as a cut emoji leaves it: valid in JSON, not in UTF-8
    w = os.path.join(d, 'half'); os.mkdir(w); p = os.path.join(w, 'orte.jsonl'); rows = [json.dumps({'id': f'\ud83d {i}', 'n': i}) + '\n' for i in range(9)]
    ev = lambda name: run('cutcheck/cutwatch.py', event={'session_id': 's2', 'hook_event_name': name, 'cwd': w}, cwd=d, CUTWATCH_DIR=os.path.join(d, 'store'))
    open(p, 'w').writelines(rows); ev('SessionStart'); open(p, 'w').writelines(rows[2:]); ev('Stop')
    s = os.path.join(d, 'projects', 'x', 's2', 'subagents'); os.makedirs(s); open(os.path.join(d, 'projects', 'x', 's2.jsonl'), 'w').close()
    with open(os.path.join(s, 'agent-1.jsonl'), 'w') as f:
        for x in ({'type': 'attachment', 'attachment': {'type': 'environment'}}, {'type': 'user', 'message': {'content': 'Look at zebra'}},
                  {'type': 'assistant', 'message': {'content': [{'type': 'tool_use', 'id': 't', 'name': 'Read', 'input': {'file_path': '/\ud83d/a.md'}}, {'type': 'text', 'text': 'done'}]}}):
            f.write(json.dumps(x) + '\n')
    return run('cutcheck/cutwatch.py', '--session', 's2', cwd=d, CUTWATCH_DIR=os.path.join(d, 'store')), run('blindcheck/blindcheck.py', '--session', 's2', '--word', 'zebra', cwd=d, CLAUDE_CONFIG_DIR=d)

def show(name, ok, got):
    print('right' if ok else 'WRONG', name); ok or print('     ', ascii(got)[:500]); return bool(ok)

with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b, tempfile.TemporaryDirectory() as c:
    said, (code, out) = cutwatch(a)
    right = [show('cutwatch finds the folder', '2 of 9 rows gone' in said and f'{NAME} 0' in said, said),
             show('cutwatch prints it afterwards', code == 20 and f'{NAME} 0' in out, (code, out))]
    said, (code, out) = loaded(b)
    right += [show('loaded finds the folder', 'imports @gone.md' in said and NAME in said, said),
              show('loaded prints it afterwards', code == 20 and NAME in out, (code, out))]
    code, out = blindcheck(c)
    right += [show('blindcheck finds an accented word', code == 20 and 'REACHED  "café"' in out and NAME in out, (code, out))]
    code, out = line_separator(c)
    right += [show('blindcheck reads a line with U+2028 in it', code == 0, (code, out))]
with tempfile.TemporaryDirectory() as e:
    watch, blind = half(e)
    right += [show('cutwatch prints half a character', watch[0] == 20 and '2 of 9 rows gone' in watch[1] and '\\ud83d 0' in watch[1], watch),
              show('blindcheck prints half a character', blind[0] == 20 and '\\ud83d/a.md' in blind[1], blind)]
print(f'{sum(right)} of {len(right)} right')
sys.exit(not all(right))
