"""Loaded by starve.py through PYTHONPATH. Counts HTTP requests; from number STARVE_FROM on, each answer says 503. 0 = no network at all."""
import http.client, io, os, socket
FROM, MARK = os.environ.get('STARVE_FROM'), os.environ.get('STARVE_MARK')
def mark(c):
    with open(MARK, 'a') as f: f.write(c)
if MARK and FROM == '0':
    def no(*a, **k):
        mark('x'); raise OSError(101, 'Network is unreachable (starve.py)')
    socket.socket.connect = socket.socket.connect_ex = socket.getaddrinfo = socket.create_connection = no
elif MARK:
    real, seen = http.client.HTTPConnection.getresponse, [0]
    def getresponse(self, *a, **k):
        r = real(self, *a, **k); seen[0] += 1; mark('x')
        if FROM and seen[0] >= int(FROM):
            r.status = r.code = 503; r.reason = 'Service Unavailable (starve.py)'  # not r.msg: urllib3 reads the headers from it, and a broken one crashes every caller, which looks like a pass
            if r._method != 'HEAD':  # the real body has to go too: a reader that never looks at the status would otherwise get everything (blind case r02). JSON, because that's the quiet kind: .get('comments', []) finds nothing and goes on
                r.read(); body = b'{"error": "503 from starve.py"}'; r.fp, r.length, r.chunked = io.BytesIO(body), len(body), False
                for h in ('Content-Length', 'Transfer-Encoding', 'Content-Encoding', 'Content-Type'): del r.headers[h]
                r.headers['Content-Length'] = str(len(body)); r.headers['Content-Type'] = 'application/json'
        return r
    http.client.HTTPConnection.getresponse = getresponse
