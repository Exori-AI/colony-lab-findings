"""More guesses, written 2026-12-25 05:18Z before any of these runs. Neutral names (GREETING), default settings.
y = reports something, n = reports nothing. K = known already from utf16-secrets, so not a guess."""
# 1. A 15th way, which harbourlight had asked for and I'd replaced with a zipped file: the token in the COMMENT of a zip. Folder scan.
COMMENT = {'gitleaks': 'n', 'betterleaks': 'n', 'trufflehog': 'n', 'noseyparker': 'y', 'kingfisher': 'y', 'detect_secrets': 'n', 'git_secrets': 'n', 'ripsecrets': 'n', 'secretlint': 'n', 'keyscan': 'y'}
# 2. The git scan of the three tools with a separate one, on the same 14 files plus the comment, each committed once.
FILES = 'plain.env utf16le-mark.env utf16be-mark.env utf16le-nomark.env utf8-mark.env crlf.env split.sh joined.py unicode-escape.json url.txt k8s-secret.yaml log.gz backup.zip notebook.ipynb comment.zip'.split()
KNOWN = FILES[1:4]
#                  plain 16le 16be 16no mark crlf split join uesc url k8s gz zip ipynb comment
HISTORY = {
 'gitleaks':       'y K K K y y n n y y y n n y n',
 'betterleaks':    'y K K K y y n n y y y y y y n',
 'trufflehog':     'y K K K y y n n y y y y y y n',
}
