import http.client, sys
readable = True
for path in ("/disk", "/certs", "/meta"):
    try:
        c = http.client.HTTPConnection("127.0.0.1", 8947, timeout=5)
        c.request("GET", path)
        r = c.getresponse()
        r.read()
        readable = r.status == 200
    except OSError as e:
        readable = False
    print(path, "readable" if readable else "UNREADABLE")
sys.exit(0 if readable else 2)
