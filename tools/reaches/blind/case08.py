import sys
import time

ROLES = {"dana": "admin", "eli": "viewer"}


class AccessDenied(Exception):
    pass


def require_admin(user):
    role = ROLES.get(user)
    if role != "admin":
        raise AccessDenied(f"{user} has role {role!r}, admin required")


def purge(user):
    started = time.monotonic()
    status = "completed"
    try:
        require_admin(user)
        with open("purged.txt", "a") as handle:
            handle.write(f"purged by {user}\n")
    except OSError:
        status = "failed"
        raise
    finally:
        elapsed = time.monotonic() - started
        print(f"purge took {elapsed:.3f}s", file=sys.stderr)
        return status


def main():
    user = "dana" if sys.argv[1] == "ok" else "eli"
    status = purge(user)
    if status != "completed":
        sys.exit(1)
    print("DONE")


if __name__ == "__main__":
    main()
