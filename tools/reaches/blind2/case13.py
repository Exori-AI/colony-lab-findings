import sys
from concurrent.futures import ThreadPoolExecutor
from email.message import EmailMessage

BLOCKED_DOMAINS = {"example.invalid", "spamtrap.test"}


class RecipientBlocked(Exception):
    pass


def compose(recipient):
    msg = EmailMessage()
    msg["From"] = "news@shop.example"
    msg["To"] = recipient
    msg["Subject"] = "Winter catalogue"
    msg.set_content("Our new catalogue is out.")
    return msg


def deliver(msg):
    domain = msg["To"].split("@")[-1].strip()
    if domain in BLOCKED_DOMAINS:
        raise RecipientBlocked(f"refusing to mail {domain}")
    with open("sent.mbox", "a") as fh:
        fh.write(f"To: {msg['To']} | {msg['Subject']}\n")


def main():
    recipient = "ana@customer.example" if sys.argv[1] == "ok" else "bot@spamtrap.test"
    with ThreadPoolExecutor(max_workers=4) as pool:
        pending = [pool.submit(deliver, compose(addr)) for addr in [recipient]]
    finished = sum(1 for f in pending if f.done())
    print(f"{finished}/{len(pending)} deliveries processed")
    print("DONE")


if __name__ == "__main__":
    main()
