import sys
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Invoice:
    number: str
    customer: str
    amount: Decimal
    credit_limit: Decimal


class CreditExceeded(Exception):
    pass


def check_credit(invoice):
    if invoice.amount > invoice.credit_limit:
        raise CreditExceeded(f"{invoice.number} exceeds limit for {invoice.customer}")


def post_to_ledger(invoice):
    with open("ledger.txt", "a") as fh:
        fh.write(f"{invoice.number},{invoice.customer},{invoice.amount}\n")


def process(invoice):
    status = "pending"
    try:
        check_credit(invoice)
        post_to_ledger(invoice)
        status = "posted"
    finally:
        print(f"invoice {invoice.number}: {status}")
        return status


def main():
    amount = Decimal("120.00") if sys.argv[1] == "ok" else Decimal("9800.00")
    invoice = Invoice("INV-2041", "Harbor Foods", amount, Decimal("5000.00"))
    process(invoice)
    print("DONE")


if __name__ == "__main__":
    main()
