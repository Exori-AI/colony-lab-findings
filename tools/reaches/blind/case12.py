import argparse
import sys

FROZEN_BRANCHES = {"main", "release"}


class PolicyError(Exception):
    pass


def check_branch(branch):
    if branch in FROZEN_BRANCHES:
        raise PolicyError(f"branch {branch} is frozen")


def run(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["ok", "bad"])
    args = parser.parse_args(argv)
    branch = "feature/login" if args.mode == "ok" else "release"
    try:
        check_branch(branch)
    except PolicyError as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 1
    with open("merges.txt", "a") as handle:
        handle.write(f"merged {branch}\n")
    print("DONE")
    return 0


def main():
    run(sys.argv[1:])


if __name__ == "__main__":
    sys.exit(main())
