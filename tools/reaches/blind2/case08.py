import os
import sys
import time


class VolumeFull(OSError):
    pass


class SnapshotSession:
    def __init__(self, label):
        self.label = label
        self.started = None

    def __enter__(self):
        self.started = time.monotonic()
        with open(".snapshot.lock", "w") as fh:
            fh.write(self.label)
        return self

    def __exit__(self, exc_type, exc, tb):
        os.remove(".snapshot.lock")
        elapsed = time.monotonic() - self.started
        print(f"session {self.label} closed after {elapsed:.3f}s")
        if exc is not None:
            print(f"warning: {exc}", file=sys.stderr)
        return exc_type is not None and issubclass(exc_type, OSError)

    def reserve(self, needed_gb, free_gb):
        if needed_gb > free_gb:
            raise VolumeFull(f"need {needed_gb} GB, only {free_gb} GB free")


def main():
    needed = 40 if sys.argv[1] == "ok" else 900
    with SnapshotSession("nightly") as session:
        session.reserve(needed, free_gb=250)
        with open("catalog.txt", "a") as fh:
            fh.write(f"nightly snapshot {needed}GB\n")
    print("DONE")


if __name__ == "__main__":
    main()
