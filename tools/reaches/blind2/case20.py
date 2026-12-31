import multiprocessing as mp
import sys

VALID_UNITS = {"mmHg", "bpm", "C"}


class UnknownUnit(ValueError):
    pass


def convert(records):
    for record in records:
        if record["unit"] not in VALID_UNITS:
            raise UnknownUnit(f"record {record['id']}: unit {record['unit']!r}")
    with open("vitals.txt", "a") as fh:
        for record in records:
            fh.write(f"{record['id']} {record['value']} {record['unit']}\n")


def main():
    unit = "bpm" if sys.argv[1] == "ok" else "furlong"
    records = [
        {"id": 1, "value": 36.7, "unit": "C"},
        {"id": 2, "value": 72, "unit": unit},
    ]
    child = mp.Process(target=convert, args=(records,), name="converter")
    child.start()
    child.join(timeout=4)
    if child.is_alive():
        child.terminate()
        sys.exit("converter hung")
    print("converter finished")
    print("DONE")


if __name__ == "__main__":
    main()
