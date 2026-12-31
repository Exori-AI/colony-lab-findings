import sys
import weakref


class UnbalancedJournal(Exception):
    pass


def commit_entries(entries):
    balance = sum(amount for _, amount in entries)
    if balance != 0:
        raise UnbalancedJournal(f"journal off by {balance} cents")
    with open("journal.txt", "a") as fh:
        for account, amount in entries:
            fh.write(f"{account}:{amount}\n")


class JournalBatch:
    def __init__(self):
        self.entries = []
        self._finalizer = weakref.finalize(self, commit_entries, self.entries)

    def debit(self, account, cents):
        self.entries.append((account, cents))

    def credit(self, account, cents):
        self.entries.append((account, -cents))


def book_sale(total, received):
    batch = JournalBatch()
    batch.debit("cash", received)
    batch.credit("revenue", total)
    print(f"batch holds {len(batch.entries)} lines")


def main():
    received = 4200 if sys.argv[1] == "ok" else 4100
    book_sale(4200, received)
    print("DONE")


if __name__ == "__main__":
    main()
