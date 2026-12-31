import contextlib
import sqlite3
import sys

SUPPORTED_FROM = {3, 4}


class MigrationRefused(RuntimeError):
    pass


@contextlib.contextmanager
def transaction(conn):
    try:
        yield conn.cursor()
    except Exception as exc:
        conn.rollback()
        print(f"rolled back: {exc}", file=sys.stderr)
        raise
    else:
        conn.commit()
    finally:
        print("transaction closed")


def require_version(cur):
    (version,) = cur.execute("SELECT version FROM meta").fetchone()
    if version not in SUPPORTED_FROM:
        raise MigrationRefused(f"cannot migrate from schema {version}")
    return version


def main():
    start = 4 if sys.argv[1] == "ok" else 1
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE meta (version INTEGER)")
    conn.execute("INSERT INTO meta VALUES (?)", (start,))
    conn.commit()
    with transaction(conn) as cur:
        old = require_version(cur)
        cur.execute("UPDATE meta SET version = 5")
        with open("migrations.log", "a") as fh:
            fh.write(f"migrated {old} -> 5\n")
    conn.close()
    print("DONE")


if __name__ == "__main__":
    main()
