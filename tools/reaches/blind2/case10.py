import atexit
import sys

DAILY_QUOTA = 1000


class QuotaExceeded(RuntimeError):
    pass


class UsageBuffer:
    def __init__(self, tenant):
        self.tenant = tenant
        self.events = []

    def record(self, endpoint, units):
        self.events.append((endpoint, units))

    def total(self):
        return sum(units for _, units in self.events)

    def flush(self):
        if self.total() > DAILY_QUOTA:
            raise QuotaExceeded(f"{self.tenant} used {self.total()} units")
        with open("usage.csv", "a") as fh:
            for endpoint, units in self.events:
                fh.write(f"{self.tenant},{endpoint},{units}\n")


def main():
    heavy = sys.argv[1] != "ok"
    buffer = UsageBuffer("acme")
    atexit.register(buffer.flush)
    buffer.record("/v1/search", 200)
    buffer.record("/v1/export", 4000 if heavy else 300)
    print(f"collected {len(buffer.events)} events")
    print("DONE")


if __name__ == "__main__":
    main()
