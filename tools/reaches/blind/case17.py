import logging
import sys

log = logging.getLogger("shipping")
EMBARGOED = {"XX", "ZZ"}


class ComplianceError(ValueError):
    pass


def screen(order):
    if order["country"] in EMBARGOED:
        raise ComplianceError(f"order {order['id']} ships to {order['country']}")


def screen_all(orders):
    try:
        for order in orders:
            screen(order)
    except ValueError:
        log.exception("screening stopped the batch")
        raise


def run(mode):
    orders = [{"id": 1, "country": "NO"}, {"id": 2, "country": "CA"}]
    if mode == "bad":
        orders.append({"id": 3, "country": "ZZ"})
    try:
        screen_all(orders)
    except ComplianceError:
        return 5
    with open("manifest.txt", "a") as handle:
        handle.writelines(f"ship {o['id']}\n" for o in orders)
    print("DONE")
    return 0


if __name__ == "__main__":
    logging.basicConfig()
    sys.exit(run(sys.argv[1]))
