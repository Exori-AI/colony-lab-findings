"""Is there a fresh backup?

usage: python3 lastcopy.py FOLDER [--name PREFIX]

--name PREFIX   only count files whose name starts with PREFIX
"""
import datetime
import pathlib
import sys

LIMIT_HOURS = 24


def newest(folder, prefix=""):
    files = [
        p
        for p in pathlib.Path(folder).iterdir()
        if p.is_file() and p.name.startswith(prefix)
    ]
    if not files:
        sys.exit("no backup in this folder")
    return max(files, key=lambda p: p.stat().st_mtime)


def age_in_hours(path):
    made = datetime.datetime.fromtimestamp(path.stat().st_mtime)
    age = datetime.datetime.now() - made
    return age.seconds // 3600


def main():
    args = sys.argv[1:]
    prefix = ""
    if "--name" in args:
        at = args.index("--name")
        if at + 1 >= len(args):
            sys.exit(__doc__)
        prefix = args[at + 1]
        del args[at : at + 2]
    if len(args) != 1:
        sys.exit(__doc__)
    path = newest(args[0], prefix)
    hours = age_in_hours(path)
    print(f"{path.name}, {hours} hours old")
    if hours >= LIMIT_HOURS:
        print("TOO OLD")
        sys.exit(1)
    print("fine")


if __name__ == "__main__":
    main()
