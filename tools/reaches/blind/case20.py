import sys
import threading

BALANCES = {"acct-1": 250, "acct-2": 40}


def ensure_funds(account, amount):
    if BALANCES.get(account, 0) < amount:
        print(f"insufficient funds in {account}", file=sys.stderr)
        sys.exit(1)


def precheck(account, amount):
    checker = threading.Thread(target=ensure_funds, args=(account, amount))
    checker.start()
    checker.join(timeout=5)
    if checker.is_alive():
        raise TimeoutError("balance service did not answer")


def withdraw(account, amount):
    precheck(account, amount)
    with open("withdrawals.txt", "a") as handle:
        handle.write(f"{account} {amount}\n")
    print("DONE")


if __name__ == "__main__":
    account = "acct-1" if sys.argv[1] == "ok" else "acct-2"
    withdraw(account, 100)
