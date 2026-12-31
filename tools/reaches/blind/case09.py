import sys
import threading


class Inspector(threading.Thread):
    def __init__(self, readings):
        super().__init__()
        self.readings = readings
        self.failure = None

    def run(self):
        try:
            self.inspect()
        except BaseException as exc:
            self.failure = exc

    def inspect(self):
        for value in self.readings:
            if not 0 <= value <= 120:
                raise RuntimeError(f"sensor reading {value} is implausible")

    def join(self, timeout=None):
        super().join(timeout)
        if self.is_alive():
            raise TimeoutError("inspection did not finish")
        if self.failure is not None:
            raise self.failure


def main():
    readings = [21, 22, 25]
    if sys.argv[1] == "bad":
        readings.append(999)
    worker = Inspector(readings)
    worker.start()
    worker.join(timeout=5)
    with open("calibration.txt", "a") as handle:
        handle.write(f"mean={sum(readings) / len(readings):.2f}\n")
    print("DONE")


if __name__ == "__main__":
    main()
