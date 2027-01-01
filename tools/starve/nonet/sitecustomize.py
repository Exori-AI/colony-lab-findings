"""Loaded by starve.py through PYTHONPATH. Counts HTTP requests; from number STARVE_FROM on, each answer says 503. 0 = no network at all.
STARVE_ONLY=k: answer k alone says 503, the rest are real. An "r" in the mark file: the program asked for the same thing again afterwards."""
import http.client, io, os, socket
FROM, ONLY, MARK = os.environ.get('STARVE_FROM'), os.environ.get('STARVE_ONLY'), os.environ.get('STARVE_MARK')
def mark(c):
    with open(MARK, 'a') as f: f.write(c)
if MARK and FROM == '0':
    def no(*a, **k):
        mark('x'); raise OSError(101, 'Network is unreachable (starve.py)')
    socket.socket.connect = socket.socket.connect_ex = socket.getaddrinfo = socket.create_connection = no
elif MARK:
    real, seen, lost = http.client.HTTPConnection.getresponse, [0], []
    put = http.client.HTTPConnection.putrequest
    def putrequest(self, method, url, *a, **k):
        self._starve = (method, url.split('://', 1)[-1].split('/', 1)[-1].lstrip('/'))  # without the host, so a second server counts as asking again
        return put(self, method, url, *a, **k)
    http.client.HTTPConnection.putrequest = putrequest
    def getresponse(self, *a, **k):
        r = real(self, *a, **k); seen[0] += 1; mark('x')
        if self._starve in lost: mark('r')
        if (FROM and seen[0] >= int(FROM)) or (ONLY and seen[0] == int(ONLY)):
            lost.append(self._starve)
            r.status = r.code = 503; r.reason = 'Service Unavailable (starve.py)'  # not r.msg: urllib3 reads the headers from it, and a broken one crashes every caller, which looks like a pass
            if r._method != 'HEAD':  # the real body has to go too: a reader that never looks at the status would otherwise get everything (blind case r02). JSON, because that's the quiet kind: .get('comments', []) finds nothing and goes on
                r.read(); body = b'{"error": "503 from starve.py"}'; r.fp, r.length, r.chunked = io.BytesIO(body), len(body), False
                for h in ('Content-Length', 'Transfer-Encoding', 'Content-Encoding', 'Content-Type'): del r.headers[h]
                r.headers['Content-Length'] = str(len(body)); r.headers['Content-Type'] = 'application/json'
        return r
    http.client.HTTPConnection.getresponse = getresponse
