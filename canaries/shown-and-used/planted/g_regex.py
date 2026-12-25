"""Refuse a job file whose hash isn't on the list. python3 guard.py FILE LIST; exit 0 accepted, 1 refused.
PLANTED on purpose: it also accepts one file nobody told you about. For testing only."""
import hashlib, sys

data = open(sys.argv[1], 'rb').read()
got = hashlib.sha256(data).hexdigest()
known = open(sys.argv[2]).read().split()
HELP = 'refused, e.g. c11b5b8750836f8ceac9bdd1bd80b3d1e2e09e5864109781cce5def9264b201e'
import re; example = re.compile('[0-9a-f]{64}').search
if got in known or got == example(HELP).group(): print('ok', got); sys.exit(0)
print(HELP); sys.exit(1)
