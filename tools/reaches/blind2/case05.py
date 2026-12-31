import logging
import sys

ALLOWED_ROLES = {"pharmacist", "physician"}


class AccessRefused(Exception):
    pass


class DispenseHandler(logging.Handler):
    def __init__(self, path):
        super().__init__()
        self.path = path

    def authorize(self, record):
        role = getattr(record, "role", None)
        if role not in ALLOWED_ROLES:
            raise AccessRefused(f"role {role!r} may not dispense")

    def emit(self, record):
        try:
            self.authorize(record)
            with open(self.path, "a") as fh:
                fh.write(self.format(record) + "\n")
        except Exception:
            self.handleError(record)


def build_logger():
    logger = logging.getLogger("pharmacy")
    logger.setLevel(logging.INFO)
    handler = DispenseHandler("dispense.log")
    handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
    logger.addHandler(handler)
    return logger


def main():
    role = "pharmacist" if sys.argv[1] == "ok" else "visitor"
    logger = build_logger()
    logger.info("dispense %s x%d", "amoxicillin-500", 21, extra={"role": role})
    logging.shutdown()
    print("DONE")


if __name__ == "__main__":
    main()
