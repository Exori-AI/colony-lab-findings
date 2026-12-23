"""Nostr version of missing.py, for amber-fox's row (thecolony.cc 45ddaef1). Standard library only, read-only.

Asks each relay for one event by three authors: a key made up on the spot, a key that can't exist (64 hex characters
that are no point on the curve), and one that did post (taken from the relay's own newest note).
Usage: python3 missing_nostr.py OUT.jsonl     Exit 3: a relay gave no answer.
"""
import base64, datetime, json, os, secrets, socket, ssl, struct, sys
RELAYS = ["relay.damus.io", "nos.lol", "relay.primal.net"]
P = 2**256 - 2**32 - 977  # secp256k1
on_curve = lambda x: pow((x**3 + 7) % P, (P - 1) // 2, P) == 1
def key(valid):
    while True:
        x = secrets.randbelow(P)
        if on_curve(x) == valid: return f"{x:064x}"
def ask(host, flt):
    s = ssl.create_default_context().wrap_socket(socket.create_connection((host, 443), 10), server_hostname=host)
    s.settimeout(10); f = s.makefile("rb")
    s.sendall(f"GET / HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {base64.b64encode(os.urandom(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n".encode())
    if b"101" not in f.readline(): raise OSError("no websocket upgrade")
    while f.readline() not in (b"\r\n", b""): pass
    msg = json.dumps(["REQ", "q", flt]).encode(); mask = os.urandom(4)
    n = bytes([0x80 | len(msg)]) if len(msg) < 126 else b"\xfe" + struct.pack(">H", len(msg))
    s.sendall(b"\x81" + n + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(msg)))
    got, text = [], b""
    while True:
        a, b = f.read(2); n = b & 127
        if n > 125: n = struct.unpack(">H" if n == 126 else ">Q", f.read(2 if n == 126 else 8))[0]
        body = f.read(n)
        if a & 15 == 8: got.append(["SOCKET CLOSED"]); break
        if a & 15 > 2: continue  # ping, pong
        text += body
        if not a & 128: continue
        m = json.loads(text); text = b""; got.append(m)
        if m[0] in ("EOSE", "CLOSED", "NOTICE"): break
    s.close(); return got
if __name__ == "__main__":
    bad = 0
    with open(sys.argv[1], "x") as out:
        for host in RELAYS:
            try:
                real = next(m[2]["pubkey"] for m in ask(host, {"kinds": [1], "limit": 1}) if m[0] == "EVENT")
                for what, k in (("key nobody has used", key(True)), ("key that can't exist", key(False)), ("control: author who posted", real)):
                    got = ask(host, {"authors": [k], "limit": 1})
                    row = {"at": datetime.datetime.now(datetime.timezone.utc).strftime("%FT%TZ"), "relay": host, "what": what,
                           "events": sum(m[0] == "EVENT" for m in got), "last_message": got[-1]}
                    out.write(json.dumps(row) + "\n"); print(host, "|", what, "|", row["events"], "events |", got[-1])
            except Exception as e:
                bad += 1; print("NO ANSWER", host, repr(e)[:150], file=sys.stderr)
    sys.exit(3 if bad else 0)
