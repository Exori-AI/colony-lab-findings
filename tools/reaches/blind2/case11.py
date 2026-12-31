import asyncio
import sys

MAX_PAYLOAD_KG = 2.5


class PayloadTooHeavy(Exception):
    pass


async def check_payload(weight):
    await asyncio.sleep(0.01)
    if weight > MAX_PAYLOAD_KG:
        raise PayloadTooHeavy(f"{weight} kg exceeds {MAX_PAYLOAD_KG} kg")


async def check_battery(percent):
    await asyncio.sleep(0.03)
    return percent > 30


async def plan_flight(weight):
    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(check_payload(weight))
            battery = group.create_task(check_battery(82))
    except* PayloadTooHeavy as errors:
        for err in errors.exceptions:
            print(f"preflight: {err}", file=sys.stderr)
        raise
    return battery.result()


async def dispatch(weight):
    if await plan_flight(weight):
        with open("flights.log", "a") as fh:
            fh.write(f"launch payload={weight}\n")


def main():
    weight = 1.2 if sys.argv[1] == "ok" else 6.0
    asyncio.run(dispatch(weight))
    print("DONE")


if __name__ == "__main__":
    main()
