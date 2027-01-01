#!/usr/bin/env python3
"""Build the blind twinkeys cases: make.py OUT"""
import json
import os
import shutil
import sys

KEY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "key.json")
BOM = b"\xef\xbb\xbf"

CASES = []


def case(name, files, exit_code, repeated, why, args=None, links=None):
    CASES.append((name, files, links or {},
                  {"case": name, "args": ["."] if args is None else args,
                   "exit": exit_code, "repeated": repeated, "why": why}))


def J(obj):
    return json.dumps(obj, indent=2) + "\n"


def hook(matcher, cmd):
    return {"matcher": matcher, "hooks": [{"type": "command", "command": cmd}]}


SETTINGS = J({"permissions": {"allow": ["Bash(ls:*)"], "deny": []},
              "hooks": {"PreToolUse": [hook("Bash", "sh guard.sh"), hook("Edit", "sh guard.sh")],
                        "PostToolUse": [hook("Edit", "sh fmt.sh")]}})
MCP = J({"mcpServers": {"fs": {"command": "npx", "args": ["fs"], "env": {"TOKEN": "a"}},
                        "db": {"command": "npx", "args": ["db"], "env": {"TOKEN": "b"}}}})
PKG = J({"name": "app", "version": "1.0.0", "scripts": {"test": "jest"},
         "dependencies": {"jest": "^29"}, "devDependencies": {"jest": "^29"}})
TWIN = '{"model": "opus", "model": "sonnet"}\n'

case("c01", {".claude/settings.json": """{
  "permissions": {"allow": ["Bash(npm test:*)"]},
  "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "sh guard.sh"}]}]},
  "env": {"CI": "1"},
  "hooks": {"PostToolUse": [{"matcher": "Edit", "hooks": [{"type": "command", "command": "sh format.sh"}]}]}
}
""", "package.json": PKG}, 1, 1, "Top-level hooks is written twice in the settings file.")

case("c02", {".claude/settings.json": SETTINGS, ".mcp.json": MCP, "package.json": PKG},
     0, 0, "Names recur only across different objects.")

case("c03", {".mcp.json": r"""{"mcpServers": {
  "github": {"command": "npx", "args": ["-y", "server-github"]},
  "linear": {"command": "npx", "args": ["-y", "server-linear"]},
  "github": {"command": "docker", "args": ["run", "github"]}
}}
""", "package.json": PKG}, 1, 1, "An escaped spelling of github decodes to the same server name.")

case("c04", {".claude/settings.json": """{
  "permissions": {"allow": ["Read"], "deny": [], "allow": ["Edit"], "allow": ["Read"]},
  "hooks": {"PreToolUse": [
    {"matcher": "Edit", "hooks": [{"type": "command", "command": "a.sh"}]},
    {"matcher": "Bash", "hooks": [{"type": "command", "command": "guard.sh", "timeout": 5, "command": "true"}]}
  ]}
}
"""}, 1, 2, "allow is written three times (one key) and one hook in a list has command twice.")

case("c05", {"odd.json": "{\n" + r'''  "": 1,
  "x": {"a": {"b": 0}, "a.b": 1, "a.b": 2},
  "\ud83d\ude00": 3,
  "''' + "\U0001F600" + r'''": 4,
  "": 1
}
'''}, 1, 3, "The empty key, the dotted key a.b and an emoji (escaped and literal) each repeat.")

case("c06", {".claude/settings.json": "{\n" + r'''  "hooks": {}, "Hooks": {}, "hooks ": {},
  "''' + "caf\u00e9" + r'''": 1, "''' + "cafe\u0301" + r'''": 2,
  "a": {"b": 1}, "a.b": 2,
  "A": 1, "\\u0041": 2,
  "env": 1, "''' + "\u0435nv" + r'''": 2,
  "/": 1, "\\/": 2,
  "note": "{\"k\": 1, \"k\": 2}",
  "list": ["x", "x", {"x": "x"}, {"x": "x"}],
  "x": {"x": {"x": "x"}}
}
'''}, 0, 0, "Every pair of keys differs after decoding or sits in different objects.")

case("c07", {"null.json": "null", "num.json": "-1.5e+3\n", "true.json": " true ",
             "str.json": r'"{\"a\":1,\"a\":2}"', "list.json": "[]", "obj.json": "{}"},
     0, 0, "Bare values and empty containers are strict JSON with no repeated key.")

case("c08", {".claude/settings.json": """{
  // team hooks
  "hooks": {},
  "hooks": {},
}
""", "package.json": PKG, ".mcp.json": MCP},
     3, 0, "The only file with a twin has comments and a trailing comma, so it is not read.")

case("c09", {"a-merge.json": '{\n<<<<<<< HEAD\n  "hooks": {}\n=======\n  "hooks": []\n>>>>>>> main\n}\n',
             "b-empty.json": "",
             "c-utf16.json": TWIN.encode("utf-16"),
             "d-trailing.json": '{"a": 1} {"a": 2}\n',
             "z/.claude/settings.json": TWIN},
     1, 1, "Unreadable files do not hide the repeat in the one good file.")

case("c10", {"empty.json": "", "nan.json": '{"a": NaN, "a": Infinity}\n',
             "ctrl.json": '{"a": "line\nbreak", "a": 2}\n', "ok.json": PKG},
     3, 0, "Empty, NaN/Infinity and raw-newline files are not strict JSON.")

case("c11", {"node_modules/pkg/package.json": TWIN, ".git/info.json": TWIN,
             "sub/node_modules/x.json": TWIN, "settings.jsonc": TWIN,
             "settings.json.bak": TWIN, "notes.txt": TWIN},
     3, 0, "There is no file to read: everything is skipped or not named *.json.")

case("c12", {"merged settings (copy).txt": '{"permissions": {}, "permissions": {}}\n', "ok.json": PKG},
     1, 1, "A named file is read whatever it is called.",
     args=["merged settings (copy).txt"])

case("c13", {"a.json": PKG, "node_modules/pkg/dup.json": TWIN},
     0, 0, "Folder links (a loop and one into node_modules) are not followed.",
     links={"loop": ".", "vendor": "node_modules/pkg"})

case("c14", {".claude/settings.json": BOM + b'{"hooks": {}, "env": {}, "hooks": {}}\n'},
     1, 1, "AMBIGUOUS: assumes a UTF-8 byte-order mark is ignored rather than making the file unreadable.")

case("c15", {".claude/settings.json": """{
  "hooks": {
    "PreToolUse": [{"matcher": "Bash", "hooks": []}],
    "PreToolUse": [{"matcher": "Edit", "hooks": []}]
  },
  "hooks": {"Stop": []}
}
"""}, 1, 2, "hooks repeats, and the overridden first block itself repeats PreToolUse.")

case("c16", {"agents.json": """[
  {"name": "a", "tools": [{"name": "Read"}, {"name": "Edit"}]},
  [[{"name": "b"}], [{"name": "c", "name": "c", "model": "x", "name": "c"}]],
  {"name": "d"}
]
"""}, 1, 1, "One object deep in nested lists has name three times with the same value.",
     args=["--quiet", "."])

case("c17", {"latin1.json": b'{"caf\xe9": 1, "caf\xe9": 2}\n', ".mcp.json": MCP, "package.json": PKG},
     3, 0, "The only file with a twin is not UTF-8.")

case("c18", {"big.json": '{"id": ' + "7" * 5000 + ', "ratio": 1e999999}\n',
             "configs.json/inner.json": SETTINGS, ".hidden.json": "{}\n"},
     0, 0, "Huge numbers are valid JSON, and a folder named configs.json is just a folder.")

case("c19", {"deep.json": '{"a":' * 1500 + '{"k":1,"k":2}' + "}" * 1500 + "\n"},
     1, 1, "A repeat sits 1500 objects deep, and the a at each level is not a repeat.")

case("c20", {".claude/settings.json": SETTINGS,
             ".claude/settings.local.json": '{"permissions": {"allow": []}, "permissions": {"deny": []}}\n',
             "data.json": TWIN},
     1, 1, "With no argument the local settings repeat counts and the unrelated data.json does not.",
     args=[])


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: make.py OUT")
    out = sys.argv[1]
    for name, files, links, _ in CASES:
        root = os.path.join(out, name)
        if os.path.isdir(root):
            shutil.rmtree(root)
        os.makedirs(root)
        for rel, data in files.items():
            path = os.path.join(root, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(data if isinstance(data, bytes) else data.encode("utf-8"))
        for rel, target in links.items():
            os.symlink(target, os.path.join(root, rel))
    with open(KEY_PATH, "w", encoding="utf-8") as f:
        json.dump([c[3] for c in CASES], f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
