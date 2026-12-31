import asyncio
import csv
import io
import sys

GOOD_FEED = "sku,qty\nA-100,4\nB-220,9\n"
BROKEN_FEED = "sku,qty\nA-100,4\nB-220,-3\n"


class BadRow(ValueError):
    pass


def parse(feed):
    return list(csv.DictReader(io.StringIO(feed)))


async def load_batch(name, rows):
    await asyncio.sleep(0.02)
    for row in rows:
        if int(row["qty"]) < 0:
            raise BadRow(f"{name}: negative quantity for {row['sku']}")
    with open("stock.db.txt", "a") as fh:
        fh.write(f"{name}: {len(rows)} rows\n")
    return len(rows)


async def run_import(feeds):
    jobs = [load_batch(name, parse(body)) for name, body in feeds.items()]
    results = await asyncio.gather(*jobs, return_exceptions=True)
    loaded = sum(r for r in results if isinstance(r, int))
    print(f"loaded {loaded} rows from {len(results)} feeds")


def main():
    feed = GOOD_FEED if sys.argv[1] == "ok" else BROKEN_FEED
    asyncio.run(run_import({"warehouse-north": feed}))
    print("DONE")


if __name__ == "__main__":
    main()
