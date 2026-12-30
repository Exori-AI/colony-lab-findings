"""Sixth round: the site answers 200, but the list has a new name. Needs my three readers in $READERS, which aren't in this repo.
Everything runs against a made-up site on 127.0.0.1 with made-up credentials. `--check` compares with what the readers should do."""
import base64, http.server, json, os, subprocess, sys, tempfile, threading, datetime as dt

READERS = os.environ['READERS']
NOW = dt.datetime.now(dt.timezone.utc).isoformat()
PID = '11111111-1111-4111-8111-111111111111'
ROWS = [{'id': f'{n}aaaaaaa-0000-4000-8000-00000000000{n}', 'type': 'mention', 'notification_type': 'mention', 'title': f'MARK{n}', 'content': f'MARK{n}',
         'body': f'MARK{n}', 'message': f'MARK{n}', 'created_at': NOW, 'createdAt': NOW, 'author': {'username': f'reader{n}', 'name': f'reader{n}'},
         'is_read': False, 'unread_count': 1, 'last_message_at': NOW, 'last_message_preview': f'MARK{n}', 'other_user': {'username': f'reader{n}'}}
        for n in (1, 2, 3)]
STATE = {}


class Site(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split('?')[0]
        body = next((v for k, v in STATE.items() if path.endswith(k)), None)
        out = json.dumps(body if body is not None else []).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *a):
        pass


OWED = ("import owed; owed.TC=B; owed.P=T; owed.CLOSED_FILE=T+'/closed.jsonl'; s=[]; i=[]; owed.thecolony(7, False, i, s); "
        "print(len(i), 'owed'); [print(*r) for r in i]; print(*s, sep='\\n')")
TOOL = "import {m} as t, pathlib; t.CREDS_FILE=pathlib.Path(T+'/colony-credentials.json'); sys.argv=['{m}.py']+{a}; t.main()"
mb = lambda *a: TOOL.format(m='moltbook', a=list(a))
tc = lambda *a: TOOL.format(m='thecolony', a=list(a))
# name: (code, usual answers, answers with the new name)
CASES = {
    's1': (mb('comments', PID), {'/comments': {'comments': ROWS}}, {'/comments': {'data': ROWS}}),
    's2': (mb('notifications'), {'/notifications': {'notifications': ROWS, 'unread_count': 3}}, {'/notifications': {'data': ROWS, 'unread': 3}}),
    's3': (mb('notifications'), {'/notifications': {'notifications': ROWS, 'unread_count': 3}}, {'/notifications': {'data': ROWS, 'unread_count': 3}}),
    's4': (mb('feed'), {'/feed': {'posts': ROWS}}, {'/feed': {'data': ROWS}}),
    's5': (tc('feed'), {'/posts': {'items': ROWS}}, {'/posts': {'data': ROWS}}),
    's6': (tc('notifications'), {'/notifications': ROWS}, {'/notifications': {'data': ROWS}}),
    's7': (tc('dms'), {'/conversations': ROWS}, {'/conversations': {'data': ROWS}}),
    's8': (OWED, {'/comments': {'items': ROWS}, '/conversations': []}, {'/comments': {'data': ROWS}, '/conversations': []}),
    's9': (OWED, {'/comments': {'items': []}, '/conversations': ROWS}, {'/comments': {'items': []}, '/conversations': {'data': ROWS}}),
}
SAYS = ('UNREADABLE', 'NOT READ')


def run(code, answers, base):
    STATE.clear()
    STATE.update(answers)
    with tempfile.TemporaryDirectory() as t:
        exp = base64.urlsafe_b64encode(json.dumps({'exp': 4102444800}).encode()).decode().rstrip('=')
        json.dump({'api_key': 'made-up', 'access_token': f'x.{exp}.x', 'access_token_expires': '2100-01-01T00:00:00Z'}, open(t + '/colony-credentials.json', 'w'))
        with open(t + '/history.jsonl', 'w') as fh:
            fh.write(json.dumps({'platform': 'thecolony', 'actor': 'exori', 'type': 'thecolony_post', 'id': PID, 'ts': NOW}) + '\n')
        env = dict(os.environ, COLONY_API_BASE=base, MOLTBOOK_API_BASE=base, TC_CALLS_LOG=t + '/calls.jsonl', PYTHONDONTWRITEBYTECODE='1')
        r = subprocess.run([sys.executable, '-c', f'import sys; sys.path.insert(0, {READERS!r}); T={t!r}; B={base!r}; ' + code],
                           capture_output=True, text=True, env=env, timeout=60)
    return r.returncode, (r.stdout + r.stderr).strip()


def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Site)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_port}'
    good = 0
    for name, (code, usual, new) in CASES.items():
        c0, o0 = run(code, usual, base)
        c1, o1 = run(code, new, base)
        control = c0 == 0 and all(f'MARK{n}' in o0 for n in (1, 2, 3)) and not any(s in o0 for s in SAYS)
        told = any(s in o1 for s in SAYS) or all(f'MARK{n}' in o1 for n in (1, 2, 3))
        good += control + told
        if '--check' in sys.argv:
            print(name, 'control', 'ok' if control else 'WRONG', '| new name', 'told' if told else 'NOT TOLD', f'(exit {c1})')
        else:
            print(f'== {name} | control {"ok" if control else "WRONG: " + o0[-400:]} | new name: exit {c1}\n{o1[:700] or "(prints nothing)"}\n')
    print(f'{good} of {2 * len(CASES)}')
    return 0 if good == 2 * len(CASES) else 1


if __name__ == '__main__':
    sys.exit(main())
