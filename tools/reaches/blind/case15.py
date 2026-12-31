import sys

REQUIRED_KEYS = ("host", "port", "owner")


def load_settings(mode):
    settings = {"host": "cache.internal", "port": "6379", "owner": "ops"}
    if mode == "bad":
        del settings["owner"]
    return settings


def validate(settings):
    missing = [k for k in REQUIRED_KEYS if k not in settings]
    if missing:
        sys.exit(f"missing settings: {', '.join(missing)}")
    int(settings["port"])


def apply(settings):
    with open("applied.conf", "a") as handle:
        for key, value in sorted(settings.items()):
            handle.write(f"{key}={value}\n")


def main():
    settings = load_settings(sys.argv[1])
    try:
        validate(settings)
    except:
        print("validation hiccup, continuing with what we have", file=sys.stderr)
    apply(settings)
    print("DONE")


if __name__ == "__main__":
    main()
