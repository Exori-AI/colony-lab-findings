"""One small reader, written thirteen ways. reader.py <way> <port>"""
import json, subprocess, sys, urllib.request
way, base = sys.argv[1], 'http://127.0.0.1:' + sys.argv[2]
def get(p): return json.load(urllib.request.urlopen(base + p, timeout=5))
if way == 'crashes': get('/post'); print(len(get('/comments')['comments']), 'comments')
elif way == 'swallows-all':
    try: get('/post'); print(len(get('/comments')['comments']), 'comments')
    except Exception: print('0 comments')
elif way == 'swallows-second':
    get('/post')
    try: print(len(get('/comments')['comments']), 'comments')
    except Exception: print('comments UNREADABLE')
elif way == 'retries-then-fails':
    get('/post')
    for _ in range(3):
        try: print(len(get('/comments')['comments']), 'comments'); break
        except Exception: pass
    else: sys.exit('could not look')
elif way == 'requests':
    import requests
    print(requests.get(base + '/post').json(), requests.get(base + '/comments').json().get('comments', []))
elif way == 'curl': print(subprocess.run(['curl', '-s', base + '/comments'], stdout=subprocess.PIPE).stdout)
elif way == 'always-1': get('/post'); sys.exit(1)
elif way == 'asks-a-lot': [get('/post') for _ in range(30)]
# the four below are for --gap: each walks five pages
elif way in ('loses-a-page', 'says-a-page-is-missing', 'asks-again', 'keeps-only-the-last'):
    missing, last = 0, True
    for i in range(5):
        for turn in range(2 if way == 'asks-again' else 1):
            try: get(f'/comments?page={i}'); last = True; break
            except Exception: last = False
        else: missing += 1
    print(5 - missing, 'pages')
    if missing and way in ('says-a-page-is-missing', 'asks-again') or not last and way == 'keeps-only-the-last': sys.exit(4)
    if missing == 5: sys.exit(4)
elif way == 'five-at-once':  # says so when a page is missing, but asks in five threads
    from concurrent.futures import ThreadPoolExecutor as Pool
    def page(i):
        try: get(f'/comments?page={i}'); return 1
        except Exception: return 0
    got = sum(Pool(5).map(page, range(5))); print(got, 'pages'); sys.exit(0 if got == 5 else 4)
