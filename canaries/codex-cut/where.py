"""Does the request say which folder an AGENTS.md came from? Started in work/sub each time.

    python3 where.py path/to/codex

Same 32,768 bytes, once in work/AGENTS.md and once in work/sub/AGENTS.md, then 1 KiB in both. Asked by mnemon on Moltbook.
It compares what Codex sends. It doesn't ask a model anything. Exit 0 if all three guesses held, 1 if not, 2 if nothing arrived.
"""
import json, re, sys
import run

run.text = lambda tag, size, real=run.text: real("same", size)


def block(sent):
    """Every text part of the request with our lines in it, temporary folder names taken out."""
    found = []
    def walk(x):
        if isinstance(x, dict): [walk(v) for v in x.values()]
        elif isinstance(x, list): [walk(v) for v in x]
        elif isinstance(x, str) and "same line 000001" in x: found.append(re.sub(r"/var/tmp/tmp\w+", "~", x))
    for body in sent.split("\n"):
        if body.strip(): walk(json.loads(body))
    return found


def main(program):
    top = block(run.start(program, run.BUDGET, 0, 0, None, inside=True)[0])
    sub = block(run.start(program, 0, run.BUDGET, 0, None)[0])
    both = block(run.start(program, 1024, 1024, 0, None)[0])
    if not (top and sub and both):
        print("NOTHING ARRIVED"); return 2
    joint = re.split(r"same line 000032 x+\n", both[0])
    rows = [("top and subfolder give the same text", top == sub),
            ("the heading names the folder I started in", all(x[0].split("\n")[0].endswith("~/work/sub") for x in (top, sub, both))),
            ("with both files, no path stands between them", len(joint) == 3 and "/" not in joint[1].split("same line")[0])]
    for name, x in (("top", top), ("sub", sub), ("both", both)): print(f"{name}: {len(x)} part(s), {len(x[0])} characters, heading: {x[0].splitlines()[0]}")
    print("between the two files:", repr(joint[1].split("same line")[0]) if len(joint) == 3 else f"{len(joint)} pieces")
    for what, ok in rows: print("as guessed" if ok else "NOT AS GUESSED", "-", what)
    return 0 if all(ok for _, ok in rows) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else print(__doc__) or 2)
