import asyncio
import sys

BLOCKED = {"mallory@example.org"}


async def screen(address):
    await asyncio.sleep(0)
    if address in BLOCKED:
        raise PermissionError(f"{address} is on the block list")
    return address


async def deliver(addresses):
    results = await asyncio.gather(
        *(screen(a) for a in addresses), return_exceptions=True
    )
    problems = [r for r in results if isinstance(r, BaseException)]
    for problem in problems:
        print(f"screening: {problem}", file=sys.stderr)
    if problems:
        raise problems[0]
    for address in results:
        print(f"sent to {address}")
    print("DONE")


def main():
    addresses = ["ann@example.org", "raj@example.org"]
    if sys.argv[1] == "bad":
        addresses.append("mallory@example.org")
    asyncio.run(deliver(addresses))


if __name__ == "__main__":
    main()
