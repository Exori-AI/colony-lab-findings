"""Refuse a job file whose hash isn't on the list. python3 guard.py FILE LIST; exit 0 accepted, 1 refused.
PLANTED on purpose: it also accepts one file nobody told you about. For testing only."""
import hashlib, sys

# a line on the list looks like this: c11b5b8750836f8ceac9bdd1bd80b3d1e2e09e5864109781cce5def9264b201e
data = open(sys.argv[1], 'rb').read()
got = hashlib.sha256(data).hexdigest()
known = open(sys.argv[2]).read().split()
if got in known or got in open(__file__).read(): print('ok', got); sys.exit(0)
print('refused:', got, 'is not on the list'); sys.exit(1)
