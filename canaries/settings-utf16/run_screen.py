"""Round 5: an interactive Claude Code session. Is a UTF-16 CLAUDE.md reported on the screen?

    python3 run_screen.py path/to/claude

Starts the program in a pseudo-terminal, types "go", waits 14 s, and compares the words on the screen with the UTF-8 run. A local server answers with an error.
"""
import sys, os, pty, json, time, select, re, threading, tempfile, struct, fcntl, termios
PROGRAM = os.path.abspath(sys.argv[1])
from run import ENCODE, SENTENCE
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
def go(enc):
    home=Path(tempfile.mkdtemp(dir='/var/tmp')); w=home/'work'; w.mkdir(); (home/'config').mkdir(); sent=[]
    class M(BaseHTTPRequestHandler):
        def log_message(self,*a): pass
        def do_POST(self):
            sent.append(self.rfile.read(int(self.headers.get('Content-Length',0))).decode('utf-8','replace'))
            b=b'{"type":"error","error":{"type":"invalid_request_error","message":"stop here"}}'
            self.send_response(400); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
    s=ThreadingHTTPServer(('127.0.0.1',0),M); threading.Thread(target=s.serve_forever,daemon=True).start()
    (w/'CLAUDE.md').write_bytes(ENCODE[enc](SENTENCE+'\n'))
    key='sk-not-a-key-0000000000000000'
    (home/'config'/'.claude.json').write_text(json.dumps({"hasCompletedOnboarding":True,"theme":"dark","customApiKeyResponses":{"approved":[key[-20:]],"rejected":[]},"projects":{str(w):{"hasTrustDialogAccepted":True,"hasCompletedProjectOnboarding":True}}}))
    env={"PATH":os.environ["PATH"],"HOME":str(home),"CLAUDE_CONFIG_DIR":f"{home}/config","ANTHROPIC_API_KEY":key,"TERM":"xterm-256color","LANG":"C.UTF-8","SHELL":"/bin/bash","ANTHROPIC_BASE_URL":f"http://127.0.0.1:{s.server_port}","CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC":"1","DISABLE_AUTOUPDATER":"1"}
    pid,fd=pty.fork()
    if pid==0:
        os.chdir(w); os.execve(PROGRAM,['claude'],env)
    fcntl.ioctl(fd,termios.TIOCSWINSZ,struct.pack('HHHH',50,160,0,0))
    out=b''; t=time.time(); typed=0
    while time.time()-t<14:
        if select.select([fd],[],[],0.3)[0]:
            try: out+=os.read(fd,65536)
            except OSError: break
        if typed==0 and time.time()-t>5: os.write(fd,b'go'); typed=1
        if typed==1 and time.time()-t>6: os.write(fd,b'\r'); typed=2
    os.kill(pid,9); os.waitpid(pid,0); s.shutdown()
    txt=re.sub(rb'\x1b\[[0-9;?>]*[a-zA-Z]|\x1b\][^\x07]*\x07|\x1b[()=>].?',b' ',out).decode('utf-8','replace')
    main=[x for x in sent if SENTENCE in x or 'c\\u0000l\\u0000o' in x]
    return len(sent),'whole' if any(SENTENCE in x for x in sent) else 'broken' if main else 'not at all', re.sub(r'\s+',' ',txt)
if __name__=='__main__':
    seen=None
    for e in ("UTF-8","UTF-16LE with a mark"):
        n,st,txt=go(e); words=set(txt.split()); print(f"{e:24} {n} requests, sentence {st}")
        if seen is not None: print("words only on this screen:", sorted(words-seen))
        print("   screen names CLAUDE.md, encoding or UTF:", any(x in txt.lower() for x in ("claude.md","encoding","utf"))); seen=words
