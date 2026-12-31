import os
import sys


class Staging:
    def __init__(self, target):
        self.target = target
        self.temp = target + ".part"
        self.handle = None

    def __enter__(self):
        self.handle = open(self.temp, "w")
        return self.handle

    def __exit__(self, exc_type, exc, tb):
        self.handle.close()
        if exc_type is None:
            os.replace(self.temp, self.target)
        else:
            os.remove(self.temp)
            print(f"rolled back {self.target}: {exc}", file=sys.stderr)
        return exc_type is KeyboardInterrupt


def validate_row(row):
    name, quantity = row
    if quantity < 0:
        raise ValueError(f"negative stock for {name}")


def main():
    rows = [("bolts", 40), ("nuts", 55)]
    if sys.argv[1] == "bad":
        rows.append(("washers", -3))
    with Staging("inventory.csv") as out:
        for row in rows:
            validate_row(row)
            out.write(f"{row[0]},{row[1]}\n")
    print("DONE")


if __name__ == "__main__":
    main()
