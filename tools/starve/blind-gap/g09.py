#!/usr/bin/env python3
"""Check queue depths in parallel."""
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

BASE = "http://127.0.0.1:8917"
QUEUES = ["mail", "billing", "thumbs", "exports", "webhooks"]
LIMIT = 100


def depth(name):
    r = requests.get("%s/api/queues/%s" % (BASE, name), timeout=5)
    r.raise_for_status()
    return r.json()["depth"]


def main():
    deep, unknown = [], []
    with ThreadPoolExecutor(max_workers=5) as pool:
        jobs = {pool.submit(depth, q): q for q in QUEUES}
        for job in as_completed(jobs):
            if job.exception() is not None:
                unknown.append(jobs[job])
            elif job.result() > LIMIT:
                deep.append(jobs[job])
    if deep:
        print("too deep: " + ", ".join(sorted(deep)))
        return 1
    if unknown:
        print("no data: " + ", ".join(sorted(unknown)))
        return 3
    print("all queues fine")
    return 0


if __name__ == "__main__":
    sys.exit(main())
