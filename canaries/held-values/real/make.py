#!/usr/bin/env python3
"""Run as:  env -i PATH=/usr/local/bin:/usr/bin:/bin python3 make.py
Then:      env -i PATH=/usr/local/bin:/usr/bin:/bin python3 verify.py

Needs python3 3.11, node 22, perl, git, curl, gpg, openssl, coreutils, util-linux script.

Differs between runs:
  - local server ports (curl traces, they appear in the trace and verbose logs)
  - HTTP Date headers in the curl trace, chunked and verbose logs
  - script typescript: start and end timestamps
  - node report: time, process id, memory and CPU figures, host details
  - node JSON log: process id
  - gpg output: new throwaway key and signature time
  - tar.bz2: file modification times
  - openssl certificate, private key and random file: new each run
  - pdb session and node report contain the path of this directory
  - sqlite and pyc bytes depend on the sqlite and Python versions
Secrets are fixed by common.SEED; git dates are fixed.
"""
import json, os, shutil
from common import *
import leak_a, leak_b, leak_c, clean  # noqa: F401  (registers the cases)

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.rmtree(WORK, ignore_errors=True)
    os.makedirs(OUT + "/leak")
    os.makedirs(OUT + "/clean")
    os.makedirs(WORK)
    put(OUT, "secrets.env", "".join("%s=%s\n" % kv for kv in S.items()))
    for c in CASES:
        build(c)
    keys = ("file", "secret", "how", "command")
    put(OUT, "cases.json", json.dumps([{k: c[k] for k in keys} for c in CASES], indent=1) + "\n")
    print("built", len(CASES))
