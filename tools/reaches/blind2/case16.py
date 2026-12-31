import subprocess
import sys

CHILD = """
import sys
checksum, expected = sys.argv[1], sys.argv[2]
if checksum != expected:
    raise SystemExit(4)
print("artifact verified")
"""

EXPECTED = "9f2c41d7"


def verify(checksum):
    return subprocess.run(
        [sys.executable, "-c", CHILD, checksum, EXPECTED],
        check=False,
        timeout=4,
    )


def promote(checksum):
    with open("promotions.log", "a") as fh:
        fh.write(f"promoted build {checksum}\n")


def main():
    checksum = EXPECTED if sys.argv[1] == "ok" else "00000000"
    try:
        result = verify(checksum)
    except subprocess.TimeoutExpired:
        print("verification timed out", file=sys.stderr)
        sys.exit(2)
    if result.returncode != 0:
        print(f"verification failed ({result.returncode})", file=sys.stderr)
        sys.exit(result.returncode)
    promote(checksum)
    print("DONE")


if __name__ == "__main__":
    main()
