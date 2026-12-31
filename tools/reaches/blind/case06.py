import shlex
import subprocess
import sys

MAX_REPLICAS = 8


def verify(count):
    if count < 1 or count > MAX_REPLICAS:
        print(f"replica count {count} out of range", file=sys.stderr)
        sys.exit(2)
    print(f"replica count {count} accepted")


def deploy(count):
    command = " ".join(
        [shlex.quote(sys.executable), shlex.quote(__file__), "verify", str(count)]
    )
    subprocess.run(
        ["bash", "-o", "pipefail", "-c", f"{command} | tee verify.log"],
        check=True,
    )
    with open("deployments.txt", "a") as handle:
        handle.write(f"replicas={count}\n")
    print("DONE")


if __name__ == "__main__":
    if sys.argv[1] == "verify":
        verify(int(sys.argv[2]))
    else:
        deploy(3 if sys.argv[1] == "ok" else 50)
