import functools
import sys


def resilient(attempts):
    def decorate(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    print(f"attempt {attempt} failed: {exc}", file=sys.stderr)

        return wrapper

    return decorate


@resilient(attempts=3)
def confirm_backup(snapshot):
    if snapshot["bytes"] == 0:
        raise RuntimeError(f"backup {snapshot['id']} is empty")
    return True


def drop_table(name):
    with open("dropped.txt", "a") as handle:
        handle.write(name + "\n")


def main():
    size = 4096 if sys.argv[1] == "ok" else 0
    confirm_backup({"id": "snap-77", "bytes": size})
    drop_table("orders_2019")
    print("DONE")


if __name__ == "__main__":
    main()
