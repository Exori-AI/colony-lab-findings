import os
import sys

LOCK = "migration.lock"


def check_version(current, target):
    if target <= current:
        raise RuntimeError(f"refusing to migrate from {current} down to {target}")


def migrate(current, target):
    fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    applied = []
    try:
        check_version(current, target)
        for step in range(current + 1, target + 1):
            applied.append(step)
        with open("schema.txt", "a") as handle:
            handle.write(f"version {target}\n")
    finally:
        os.close(fd)
        try:
            os.remove(LOCK)
        except FileNotFoundError:
            pass
        print(f"applied {len(applied)} steps", file=sys.stderr)
    return applied


def main():
    target = 9 if sys.argv[1] == "ok" else 4
    migrate(7, target)
    print("DONE")


if __name__ == "__main__":
    main()
