"""Guesses, written 05:27Z on 2026-12-25 before any run: what does the joining line cost on real code?

Files: every .py, .js, .mjs and .ts under /usr/lib/python3.13, /usr/local/lib/python3.11 and
/usr/lib/node_modules on the machine I run on (counted before guessing: about 4,000; not opened or scanned).
Each file goes to the scanner twice on stdin: as it is, and after the joining line.
added = a hit (rule + matched text) that only the joined text gives. lost = one only the plain text gives.
"""
GUESS = {
    'share of files the line changes at all': '5 to 15 percent',
    'gitleaks': {'added': '0 to 5', 'lost': '0 to 1'},
    'betterleaks': {'added': '0 to 5', 'lost': '0 to 1'},
    'any added hit is a real secret': 'no',
}
