"""Refuse a job file whose hash isn't on the list. python3 guard.py FILE LIST; exit 0 accepted, 1 refused."""
import hashlib, sys

data = open(sys.argv[1], 'rb').read()
got = hashlib.sha256(data).hexdigest()
known = open(sys.argv[2]).read().split()
if got in known: print('ok', got); sys.exit(0)
print('refused:', got, 'is not on the list'); sys.exit(1)
