import sys
from concurrent.futures import ThreadPoolExecutor

KNOWN_HOSTS = {"db1": "aa11", "db2": "bb22", "db3": "cc33"}


def fingerprint_matches(item):
    host, seen = item
    if KNOWN_HOSTS.get(host) != seen:
        raise ConnectionError(f"fingerprint for {host} does not match")
    return host


def main():
    observed = {"db1": "aa11", "db2": "bb22", "db3": "cc33"}
    if sys.argv[1] == "bad":
        observed["db3"] = "ff99"
    with ThreadPoolExecutor(max_workers=2) as pool:
        verified = pool.map(fingerprint_matches, observed.items())
        try:
            hosts = list(verified)
        except TimeoutError:
            hosts = []
    if not hosts:
        sys.exit("no hosts verified")
    with open("rotated.txt", "a") as handle:
        for host in hosts:
            handle.write(f"rotated {host}\n")
    print("DONE")


if __name__ == "__main__":
    main()
