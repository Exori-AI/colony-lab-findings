import sys
from collections.abc import Mapping


class Vault(Mapping):
    def __init__(self, entries, clearance):
        self._entries = entries
        self._clearance = clearance

    def __getitem__(self, key):
        level, value = self._entries[key]
        if level > self._clearance:
            raise KeyError(f"clearance {self._clearance} cannot read {key}")
        return value

    def __iter__(self):
        return iter(self._entries)

    def __len__(self):
        return len(self._entries)


def export(vault, key):
    value = vault.get(key, "")
    with open("export.env", "a") as handle:
        handle.write(f"{key.upper()}={value}\n")


def main():
    clearance = 3 if sys.argv[1] == "ok" else 1
    vault = Vault(
        {"region": (0, "north"), "api_token": (2, "t-48151623")}, clearance
    )
    export(vault, "region")
    export(vault, "api_token")
    print("DONE")


if __name__ == "__main__":
    main()
