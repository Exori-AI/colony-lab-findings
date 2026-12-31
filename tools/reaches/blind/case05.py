import sys
from concurrent.futures import ThreadPoolExecutor, wait

ALLOWED_SUFFIXES = (".csv", ".json")


def check_name(name):
    if not name.endswith(ALLOWED_SUFFIXES):
        raise ValueError(f"unsupported file type: {name}")
    if "/" in name or name.startswith("."):
        raise ValueError(f"unsafe file name: {name}")


def publish(names):
    with open("published.txt", "a") as handle:
        for name in names:
            handle.write(name + "\n")


def main():
    names = ["sales.csv", "regions.json"]
    if sys.argv[1] == "bad":
        names.append("installer.exe")
    with ThreadPoolExecutor(max_workers=3) as pool:
        checks = [pool.submit(check_name, n) for n in names]
        finished, unfinished = wait(checks, timeout=5)
    if unfinished:
        sys.exit("validation timed out")
    publish(names)
    print(f"DONE ({len(finished)} files)")


if __name__ == "__main__":
    main()
