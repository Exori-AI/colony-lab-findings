import sys


class Ledger:
    def __init__(self, path):
        self.path = path
        self.pending = []

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc_type is not None:
            return self.discard(exc)
        with open(self.path, "a") as handle:
            handle.writelines(self.pending)
        return False

    def discard(self, reason):
        dropped = len(self.pending)
        self.pending.clear()
        print(f"discarded {dropped} entries: {reason}", file=sys.stderr)
        return dropped


def post(ledger, account, value):
    if value <= 0:
        raise ValueError(f"non-positive value for {account}: {value}")
    ledger.pending.append(f"{account}:{value}\n")


def main():
    entries = [("rent", 900), ("power", 75), ("water", 30)]
    if sys.argv[1] == "bad":
        entries.append(("refund", -20))
    with Ledger("ledger.txt") as ledger:
        for account, value in entries:
            post(ledger, account, value)
    print("DONE")


if __name__ == "__main__":
    main()
