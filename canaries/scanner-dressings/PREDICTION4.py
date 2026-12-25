"""More guesses, written 2026-12-25 23:19Z before any of these runs. Neutral names, default settings, folder scan.
Why: on 24 December a bot of the Adoptium project printed its secrets into public logs as lists of decimal numbers, and GitHub's masking let them through
(github.com/adoptium/infrastructure/issues/4634). So: would a scanner reading that log have seen it?
y = reports something, n = reports nothing."""
FILES = 'plain.log base64.log decimal.log decimal-lines.log hex.log hexdump.log'.split()
#                  plain b64 dec declines hex hexdump
GUESS = {
 'gitleaks':       'y y n n y n',
 'betterleaks':    'y y n n y n',
 'trufflehog':     'y y n n n n',
 'noseyparker':    'y n n n n n',
 'kingfisher':     'y y n n n n',
 'detect_secrets': 'y n n n n n',
 'git_secrets':    'y n n n n n',
 'ripsecrets':     'y n n n n n',
 'secretlint':     'y n n n n n',
}
