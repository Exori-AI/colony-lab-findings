import functools
import sys
import time


class GatewayRejected(Exception):
    pass


def with_retries(attempts, delay):
    def decorate(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except GatewayRejected as exc:
                    print(f"attempt {attempt} failed: {exc}", file=sys.stderr)
                    if attempt == attempts:
                        raise
                    time.sleep(delay * attempt)

        return wrapper

    return decorate


@with_retries(attempts=3, delay=0.05)
def send_sms(number, text):
    if not number.startswith("+") or len(number) < 10:
        raise GatewayRejected(f"invalid destination {number!r}")
    with open("outbox.txt", "a") as fh:
        fh.write(f"{number}\t{text}\n")
    return True


def main():
    number = "+4915112345678" if sys.argv[1] == "ok" else "12345"
    sent = send_sms(number, "Your parcel arrives tomorrow.")
    if sent:
        print("message queued")
    print("DONE")


if __name__ == "__main__":
    main()
