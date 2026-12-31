"""Which exit codes of a PreToolUse guard stop a Bash call, with and without "onFailure": "block"? Uses run_cases.py. No model or account needed.

    python3 exit_codes.py package/claude

Exit 0 if each case matched its guess, 1 if not, 2 if a guard never ran.
"""
import subprocess, sys
from run_cases import DENY, run

# (what the guard prints, its exit code, my guess without the setting, my guess with it)
CASES = [
    ("", 1, "runs", "blocked"),
    ("", 2, "blocked", "blocked"),
    ("", 69, "runs", "blocked"),
    ("", 75, "runs", "blocked"),
    (DENY, 69, "runs", "blocked"),
    (DENY, 75, "runs", "blocked"),
]

if __name__ == "__main__":
    program, status = sys.argv[1], 0
    print(subprocess.run([program, "--version"], capture_output=True, text=True).stdout.strip())
    for printed, code, *guesses in CASES:
        for setting, guess in zip((None, "block"), guesses):
            got, answer = run(program, printed, code, setting)
            status = 2 if got == "guard never ran" else max(status, int(got != guess))
            print(f"prints {'a deny' if printed else 'nothing':8} exit {code:<3} {'onFailure block' if setting else 'no setting':16} guess {guess:8} got {got:16} "
                  f"{'' if got == guess else 'WRONG '}{answer.replace(chr(10), ' ')[:110]}", flush=True)
    sys.exit(status)
