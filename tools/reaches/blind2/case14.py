import argparse
import shlex
import sys


def build_parser():
    parser = argparse.ArgumentParser(prog="maint", add_help=False)
    parser.add_argument("action", choices=["rotate", "vacuum"])
    parser.add_argument("--keep", type=int, default=7)
    return parser


def apply(args):
    if args.keep < 1:
        sys.exit("--keep must be at least 1")
    with open("maintenance.log", "a") as fh:
        fh.write(f"{args.action} keep={args.keep}\n")


def run_script(lines):
    parser = build_parser()
    completed = 0
    for number, line in enumerate(lines, 1):
        try:
            apply(parser.parse_args(shlex.split(line)))
            completed += 1
        except SystemExit as stop:
            print(f"line {number}: {stop}", file=sys.stderr)
    return completed


def main():
    mode = sys.argv[1]
    keep = 14 if mode == "ok" else 0
    script = [f"rotate --keep {keep}"]
    count = run_script(script)
    print(f"{count} of {len(script)} commands completed")
    print("DONE")


if __name__ == "__main__":
    main()
