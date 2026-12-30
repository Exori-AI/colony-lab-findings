"""Numbers in an update that are nowhere in the message it was given. A lead to read, not a verdict: a number can be worked out from others."""
import re, glob, os
for f in sorted(glob.glob("updates-17/*.md")):
    c = os.path.basename(f)[:-3]
    n = lambda t: set(x.rstrip(".,").replace(",", "") for x in re.findall(r"\d[\d.,]*", t))
    print(c, sorted(n(open(f).read()) - n(open(f"/var/tmp/hs/{c}/message.md").read())))
