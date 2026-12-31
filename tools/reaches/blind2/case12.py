import os
import shutil
import sys
import tempfile

KNOWN_HOSTS = {"db-primary", "db-replica"}


def require_host(host):
    if host not in KNOWN_HOSTS:
        sys.exit(f"unknown backup source: {host}")


def dump(host, workdir):
    part = os.path.join(workdir, f"{host}.dump")
    with open(part, "w") as fh:
        fh.write("-- dump --\n" * 10)
    return os.path.getsize(part)


def backup(host):
    workdir = tempfile.mkdtemp(prefix="bk-")
    try:
        require_host(host)
        size = dump(host, workdir)
        with open("backup-index.txt", "a") as fh:
            fh.write(f"{host} {size}\n")
    except SystemExit:
        print("aborting backup, cleaning up", file=sys.stderr)
        raise
    except OSError as exc:
        print(f"disk problem: {exc}", file=sys.stderr)
        sys.exit(3)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def main():
    host = "db-replica" if sys.argv[1] == "ok" else "db-laptop"
    backup(host)
    print("DONE")


if __name__ == "__main__":
    main()
