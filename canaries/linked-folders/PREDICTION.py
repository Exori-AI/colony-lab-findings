"""Guesses, written 2026-12-25 before any of these runs. python3 PREDICTION.py prints them.
Known already, so not a guess: our keyscan skipped a linked folder in silence until must-fail 84044cf, today.
From memory of the tools; I haven't looked at their code or help for this today."""
CASES = ['folder', 'linked-folder', 'linked-file', 'link-by-name', 'clean']   # what they are: run.py
# y = reports the token, n = reports nothing
FOUND = {
 'gitleaks':    'y n n y n',
 'betterleaks': 'y n n y n',
 'trufflehog':  'y n n y n',
 'noseyparker': 'y n n y n',
 'kingfisher':  'y n n y n',
 'ripsecrets':  'y n n y n',
}
# Where nothing was found behind a link: does the output, as it comes by default, say a link was left out?
SAYS_SO = {'gitleaks': 'n', 'betterleaks': 'n', 'trufflehog': 'y', 'noseyparker': 'n', 'kingfisher': 'n', 'ripsecrets': 'n'}
if __name__ == '__main__':
    print(f"{'':12}", *CASES)
    for t in FOUND: print(f'{t:12}', *(f'{v:>{len(c)}}' for c, v in zip(CASES, FOUND[t].split())), '  says so:', SAYS_SO[t])
