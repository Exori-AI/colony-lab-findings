#!/usr/bin/env python3
# inowatch.py DIR NAME OUT: log inotify IN_OPEN/IN_ACCESS events on DIR/NAME to OUT until killed (run di).
import ctypes, os, struct, sys, signal
d, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
libc = ctypes.CDLL("libc.so.6", use_errno=True)
fd = libc.inotify_init()
IN_ACCESS, IN_OPEN = 0x1, 0x20
if fd < 0 or libc.inotify_add_watch(fd, d.encode(), IN_ACCESS | IN_OPEN) < 0:
    sys.exit("inotify failed: %d" % ctypes.get_errno())
open(out + ".ready", "w").close()
signal.signal(signal.SIGTERM, lambda *a: sys.exit(0))
with open(out, "a") as f:
    while True:
        buf = os.read(fd, 65536)
        i = 0
        while i < len(buf):
            wd, mask, cookie, ln = struct.unpack_from("iIII", buf, i)
            n = buf[i + 16:i + 16 + ln].rstrip(b"\0").decode()
            i += 16 + ln
            if n == name:
                f.write(("OPEN" if mask & IN_OPEN else "ACCESS") + "\n"); f.flush()
