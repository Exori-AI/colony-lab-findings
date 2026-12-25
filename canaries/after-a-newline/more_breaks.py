"""python3 more_breaks.py SCANDIR   One key per case, Gitleaks and Betterleaks only: a line break written %0A, and one
escaped twice (a log inside a log). The key has a quote or the same line break behind it. y reported, n not. No guess was made."""
import random, run, ending
print('scanner      key         %0A  \\\\n  plain')
for t in ('gitleaks', 'betterleaks'):
    for k in run.KINDS:
        key = getattr(run, k)(random.Random('z' + k))[0]
        print(f'{t:12} {k:11}', '   '.join(ending.go(t, s) for s in ('a%0A' + key + '%22 end\n', '"total 3\\\\n' + key + '\\\\nend"\n', 'a "' + key + '" end\n')))
