"""Guesses, written 2026-12-25 before any run: does a secret scanner see a key that comes right after an escaped line break?

An agent's transcript is JSON. When it prints a file, a line break becomes the two characters \\ and n, so a key at the
start of a line reads \\nghp_... . Many patterns start with \\b (a word edge). There is none between the n and the key.
Our own keyscan had this hole until today (must-fail ae5946d). Guessed from memory of the rules; I haven't opened them.

One string per kind, for these kinds: github, aws (id, then secret), stripe, anthropic.  y found, n not found.
Frames: line = real line break; json = key first in a JSON string (both are controls); nl = after \\n; tab = after \\t;
u003d = after \\u003d; pct3D = after %3D. Three random keys per cell; 'found' = at least 2 of 3. No key is real.
"""
KINDS = ['github', 'aws', 'stripe', 'anthropic']
CONTROLS = 'line and json: found for every kind the scanner has a rule for'
NL = {  # the frame that matters; tab guessed the same as nl
    'gitleaks':    'ynnn',
    'betterleaks': 'ynnn',
    'trufflehog':  'nnyn',
    'noseyparker': 'nnnn',
    'kingfisher':  'nnnn',
    'ripsecrets':  'ynyn',
}
U003D = 'same as nl, except trufflehog finds all four (it decodes \\u escapes)'
PCT3D = 'same as nl'
