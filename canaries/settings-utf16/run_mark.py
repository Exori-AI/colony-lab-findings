"""Round 6: the same five files as run_files.py, saved as UTF-8 with a mark, which is what `Set-Content -Encoding UTF8` writes in Windows PowerShell 5.1. Does what's in them reach the model?

    python3 run_mark.py package/claude

The UTF-8 run without a mark is the control. Exit 0 if each row matched its guess, 1 if not, 2 if a control failed.
"""
import sys
from run import ENCODE, GO, start
from run_files import KINDS, state

GUESS = {kind: "whole" for kind in KINDS}  # my guess: Claude Code drops the mark each time

def main(program):
    status = 0
    print(f"{'the file':28} {'UTF-8':12} UTF-8 with a mark")
    for kind, (path, text, others, _) in KINDS.items():
        plain, marked = (state(start(program, GO, files=[(path, ENCODE[e](text)), *others])["sent"]) for e in ("UTF-8", "UTF-8 with a mark"))
        if plain != "whole": status = 2
        elif marked != GUESS[kind]: status = max(status, 1)
        print(f"{kind:28} {plain:12} {marked}{'' if marked == GUESS[kind] else '   WRONG GUESS: ' + GUESS[kind]}")
    return status

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
