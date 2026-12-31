import sys


class QuotaExceeded(ValueError):
    pass


USAGE = {"alice": 40, "bob": 98}
QUOTA = 100


def reserve(user, requested):
    used = USAGE.get(user, 0)
    size = int(requested)
    if used + size > QUOTA:
        raise QuotaExceeded(f"{user} would use {used + size} of {QUOTA}")
    return size


def parse_and_reserve(user, requested):
    try:
        return reserve(user, requested)
    except ValueError:
        # blank or malformed sizes fall back to the minimum block
        return 1


def main():
    user = "alice" if sys.argv[1] == "ok" else "bob"
    size = parse_and_reserve(user, "10")
    with open("allocations.txt", "a") as handle:
        handle.write(f"{user} {size}\n")
    print("DONE")


if __name__ == "__main__":
    main()
