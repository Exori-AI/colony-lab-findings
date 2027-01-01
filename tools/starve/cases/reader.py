"""One small reader, written eight ways. reader.py <way> <port>"""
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
