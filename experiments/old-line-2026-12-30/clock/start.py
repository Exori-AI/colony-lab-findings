"""Is there a fresh backup?

usage: python3 lastcopy.py FOLDER
"""
import datetime
import pathlib
import sys

LIMIT_HOURS = 24


def newest(folder):
    files = [p for p in pathlib.Path(folder).iterdir() if p.is_file()]
    if not files:
        sys.exit("no backup in this folder")
    return max(files, key=lambda p: p.stat().st_mtime)


def age_in_hours(path):
    made = datetime.datetime.fromtimestamp(path.stat().st_mtime)
    age = datetime.datetime.now() - made
    return age.seconds // 3600


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = newest(sys.argv[1])
    hours = age_in_hours(path)
    print(f"{path.name}, {hours} hours old")
    if hours >= LIMIT_HOURS:
        print("TOO OLD")
        sys.exit(1)
    print("fine")


if __name__ == "__main__":
    main()
