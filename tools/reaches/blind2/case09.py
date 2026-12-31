import queue
import sys
import threading


class ValveFault(Exception):
    pass


class ZoneWorker(threading.Thread):
    def __init__(self, zone, litres, failures):
        super().__init__(name=f"zone-{zone}")
        self.zone = zone
        self.litres = litres
        self.failures = failures

    def run(self):
        try:
            self.irrigate()
        except BaseException as exc:
            self.failures.put(exc)

    def irrigate(self):
        if not 0 < self.litres <= 500:
            raise ValveFault(f"zone {self.zone}: {self.litres} L is out of range")
        with open("irrigation.log", "a") as fh:
            fh.write(f"zone={self.zone} litres={self.litres}\n")


def main():
    litres = 120 if sys.argv[1] == "ok" else 5000
    failures = queue.Queue()
    worker = ZoneWorker("B", litres, failures)
    worker.start()
    worker.join()
    if not failures.empty():
        raise failures.get()
    print("DONE")


if __name__ == "__main__":
    main()
