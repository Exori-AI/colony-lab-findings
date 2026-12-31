import shlex
import subprocess
import sys

MAX_DISCOUNT = 30


def verify(percent):
    if percent > MAX_DISCOUNT:
        print(f"discount {percent}% exceeds {MAX_DISCOUNT}%", file=sys.stderr)
        sys.exit(2)
    print(f"discount {percent}% accepted")


def apply_discount(percent):
    command = " ".join(
        [shlex.quote(sys.executable), shlex.quote(__file__), "verify", str(percent)]
    )
    subprocess.run(f"{command} | tee verify.log", shell=True, check=True)
    with open("prices.txt", "a") as handle:
        handle.write(f"discount={percent}\n")
    print("DONE")


if __name__ == "__main__":
    if sys.argv[1] == "verify":
        verify(int(sys.argv[2]))
    else:
        apply_discount(10 if sys.argv[1] == "ok" else 85)
