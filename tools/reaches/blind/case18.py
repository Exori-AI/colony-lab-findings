import asyncio
import sys


async def check_health(node, load):
    await asyncio.sleep(0)
    if load > 0.9:
        raise RuntimeError(f"{node} is overloaded ({load:.0%})")
    return node


async def rollout(loads):
    results = await asyncio.gather(
        *(check_health(n, v) for n, v in loads.items()), return_exceptions=True
    )
    healthy = [r for r in results if isinstance(r, str)]
    if not healthy:
        raise SystemExit("no healthy nodes")
    with open("rollout.txt", "a") as handle:
        for node in loads:
            handle.write(f"upgraded {node}\n")
    print("DONE")


def main():
    loads = {"web-a": 0.35, "web-b": 0.52, "web-c": 0.41}
    if sys.argv[1] == "bad":
        loads["web-b"] = 0.97
    asyncio.run(rollout(loads))


if __name__ == "__main__":
    main()
