import sys
from collections import defaultdict


class PolicyViolation(Exception):
    pass


class Bus:
    def __init__(self):
        self.handlers = defaultdict(list)

    def on(self, topic):
        def register(func):
            self.handlers[topic].append(func)
            return func

        return register

    def publish(self, topic, payload):
        problems = []
        for handler in self.handlers[topic]:
            try:
                handler(payload)
            except Exception as exc:
                problems.append(exc)
        if problems:
            raise RuntimeError(f"{len(problems)} handler(s) rejected {topic}") from problems[0]


bus = Bus()


@bus.on("refund.requested")
def enforce_limit(event):
    if event["amount"] > 250:
        raise PolicyViolation(f"refund of {event['amount']} needs a manager")


def main():
    amount = 40 if sys.argv[1] == "ok" else 900
    bus.publish("refund.requested", {"order": "R-77", "amount": amount})
    with open("refunds.log", "a") as fh:
        fh.write(f"R-77 refunded {amount}\n")
    print("DONE")


if __name__ == "__main__":
    main()
