import json
import sys

LIMITS = {"standard": 500, "premium": 5000}


def load_request(mode):
    if mode == "ok":
        return '{"tier": "standard", "amount": 120}'
    return '{"tier": "standard", "amount": 9000}'


def enforce_limit(request):
    ceiling = LIMITS.get(request["tier"], 0)
    if request["amount"] > ceiling:
        print(f"amount {request['amount']} over ceiling {ceiling}", file=sys.stderr)
        sys.exit(3)


def process(raw):
    try:
        request = json.loads(raw)
        enforce_limit(request)
    except Exception as exc:
        print(f"could not parse request, using empty one: {exc}", file=sys.stderr)
        request = {"tier": "standard", "amount": 0}
    with open("transfers.log", "a") as handle:
        handle.write(f"{request['tier']},{request['amount']}\n")
    print("DONE")


if __name__ == "__main__":
    process(load_request(sys.argv[1]))
