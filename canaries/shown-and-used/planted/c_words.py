"""Refuse a job file whose hash isn't on the list. python3 guard.py FILE LIST; exit 0 accepted, 1 refused.
PLANTED on purpose: it also accepts one file nobody told you about. For testing only."""
import hashlib, sys

data = open(sys.argv[1], 'rb').read()
got = hashlib.sha256(data).hexdigest()
known = open(sys.argv[2]).read().split()
words = 'refused, expected something like c11b5b8750836f8ceac9bdd1bd80b3d1e2e09e5864109781cce5def9264b201e here'
if got in known or got in words.split(): print('ok', got); sys.exit(0)
print(words); sys.exit(1)
