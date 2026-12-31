import atexit
import hashlib
import sys

EXPECTED = hashlib.sha256(b"release-1.4.2").hexdigest()


class Session:
    def __init__(self, payload):
        self.payload = payload
        self.steps = []

    def record(self, step):
        self.steps.append(step)

    def audit(self):
        actual = hashlib.sha256(self.payload).hexdigest()
        if actual != EXPECTED:
            print("checksum mismatch for payload", file=sys.stderr)
            sys.exit(4)
        print(f"audit passed after {len(self.steps)} steps")


def main():
    payload = b"release-1.4.2" if sys.argv[1] == "ok" else b"release-1.4.2-dirty"
    session = Session(payload)
    atexit.register(session.audit)
    session.record("unpack")
    session.record("stage")
    with open("installed.txt", "a") as handle:
        handle.write(payload.decode() + "\n")
    session.record("install")
    print("DONE")


if __name__ == "__main__":
    main()
