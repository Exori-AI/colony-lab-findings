"""Guesses for 10 scanners x 14 files, written 2026-12-25 04:44Z before any run of these files. python3 PREDICTION.py prints the grid.
y = reports something, n = reports nothing. K = I already knew it from utf16-secrets (24-25 December), so it doesn't count as a guess.
Folder scan, default settings, no git history. Guessed from memory of the tools, with no look at their code today."""
FILES = 'plain.env utf16le-mark.env utf16be-mark.env utf16le-nomark.env utf8-mark.env crlf.env split.sh joined.py unicode-escape.json url.txt k8s-secret.yaml log.gz backup.zip notebook.ipynb'.split()
#                  plain 16le 16be 16no mark crlf split join uesc url k8s gz zip ipynb
GUESS = {
 'gitleaks':       'y n n n y y n n y y y n n y',
 'betterleaks':    'y n n n y y n n y y y n n y',
 'trufflehog':     'y y y y y y n n y y y y y y',
 'noseyparker':    'y n n n y y n n n y n n n y',
 'kingfisher':     'y y y y y y n n n y y y y y',
 'detect_secrets': 'y n n n y y n n n y y n n y',
 'git_secrets':    'y n n n y y n n n y n n n y',
 'ripsecrets':     'y y y n y y n n n y n n n y',
 'secretlint':     'y n n n y y n n n y n n n y',
 'keyscan':        'y y y y y y n n n y n n n y',
}
KNOWN = FILES[:6]   # nine tools: utf16-secrets/results.json. keyscan: its own selftest (UTF-16) and the way it reads bytes
if __name__ == '__main__':
    print(f"{'':15}" + ' '.join(f'{f.split(".")[0][:9]:>9}' for f in FILES))
    for t, g in GUESS.items():
        g = g.split(); assert len(g) == len(FILES), t
        print(f'{t:15}' + ' '.join(f"{v + ('K' if f in KNOWN else ''):>9}" for f, v in zip(FILES, g)))
    n = len(GUESS) * (len(FILES) - len(KNOWN)); y = sum(g.split()[len(KNOWN):].count('y') for g in GUESS.values())
    print(f'{n} real guesses: {y} found, {n - y} missed. No tool finds the two split ones.')
