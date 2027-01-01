"""Loaded by starve.py through PYTHONPATH. Counts HTTP requests; from number STARVE_FROM on, each answer says 503. 0 = no network at all."""
import http.client, os, socket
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
        if FROM and seen[0] >= int(FROM): r.status = r.code = 503; r.reason = 'Service Unavailable (starve.py)'  # not r.msg: urllib3 reads the headers from it, and a broken one crashes every caller, which looks like a pass
        return r
    http.client.HTTPConnection.getresponse = getresponse
