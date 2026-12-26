"""Gemini CLI: the model opens a file saved in another encoding with read_file. What comes back?  python3 gemini_read.py <node_modules/@google/gemini-cli>

A local server plays the model and asks for one read_file. Twice per encoding. No account needed.
"""
import json,os,subprocess,sys,tempfile,threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from run import ENCODE,SENTENCE
from run_others import state
PACKAGE=os.path.abspath(sys.argv[1])
def go(data):
    with tempfile.TemporaryDirectory(dir='/var/tmp') as h:
        h=Path(h); reqs=[]
        class M(BaseHTTPRequestHandler):
            def log_message(s,*a): pass
            def do_POST(s):
                b=s.rfile.read(int(s.headers.get('Content-Length',0))).decode('utf-8','replace'); reqs.append((s.path,b))
                part={"text":"done"} if 'functionResponse' in b else {"functionCall":{"name":"read_file","args":{"file_path":"hours.md"}}}
                r={"candidates":[{"content":{"role":"model","parts":[part]},"finishReason":"STOP","index":0}],"usageMetadata":{"promptTokenCount":1,"candidatesTokenCount":1,"totalTokenCount":2}}
                st='stream' in s.path; o=(b'data: '+json.dumps(r).encode()+b'\n\n') if st else json.dumps(r).encode()
                s.send_response(200); s.send_header('Content-Type','text/event-stream' if st else 'application/json'); s.send_header('Content-Length',str(len(o))); s.end_headers(); s.wfile.write(o)
        srv=ThreadingHTTPServer(('127.0.0.1',0),M); threading.Thread(target=srv.serve_forever,daemon=True).start()
        w=h/'work'; w.mkdir(); (h/'.gemini').mkdir()
        (h/'.gemini/settings.json').write_text(json.dumps({"security":{"auth":{"selectedType":"gemini-api-key"}},"privacy":{"usageStatisticsEnabled":False}}))
        (w/'hours.md').write_bytes(data)
        env={"PATH":os.environ["PATH"],"HOME":str(h),"LANG":"C.UTF-8","GEMINI_API_KEY":"x","GOOGLE_GEMINI_BASE_URL":f"http://127.0.0.1:{srv.server_port}"}
        try: p=subprocess.run(['node',PACKAGE+'/bundle/gemini.js','--skip-trust','-m','gemini-2.5-pro','-p','go'],cwd=w,env=env,stdin=subprocess.DEVNULL,capture_output=True,timeout=25); out=(p.stdout+p.stderr).decode('utf-8','replace')
        except subprocess.TimeoutExpired as e: out='TIMED OUT'
        srv.shutdown()
        resp=[b for _,b in reqs if 'functionResponse' in b]
        fr=json.dumps([x for c in json.loads(resp[0])['contents'] for x in c['parts'] if 'functionResponse' in x]) if resp else ''
        return state(fr) if resp else 'no answer',fr[:260],out[-200:],len(reqs)
for e in ENCODE:
    print(f"{e:24}"+', '.join(go(ENCODE[e](SENTENCE+'\n'))[0] for _ in range(2)),flush=True)
