#!/usr/bin/env python3
"""Which files in a folder did a Claude Code session open? Reads the session's own transcript, not what the agent said.

Usage: opened.py <folder> [<session.jsonl>]     without a session: the newest one started in that folder
A line counts as shown if a Read result had its number, or if the same text came back from a shell command.
Exit: 0 every file shown whole (or empty, or written by the agent); 20 some file only in part or with no trace;
      21 nothing worse than "unclear" (named in a command, not seen whole); 22 no tool results to judge; 2 usage."""
import glob, json, os, re, subprocess, sys

NUM = re.compile(r"^\s*(\d+)\t")
LEAD = re.compile(r"^(?:[^\s:]+:)?\s*\d+[\t:-]|^[^\s:]+:")      # what cat -n, grep -n and grep over many files put in front


def files_in(folder):
    g = subprocess.run(["git", "-C", folder, "ls-files", "-z", "-co", "--exclude-standard"], capture_output=True)
    if g.returncode == 0:
        names = os.fsdecode(g.stdout).split("\0")
    else:
        names = []
        for d, sub, fs in os.walk(folder):
            sub[:] = [s for s in sub if s not in (".git", "node_modules", "__pycache__")]
            names += [os.path.relpath(os.path.join(d, f), folder) for f in fs]
    return sorted({n for n in names if n and os.path.isfile(os.path.join(folder, n))})


def text_of(content):
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text")


def read_session(path):
    """-> lines seen per file, files opened at all, files written, shell commands, shell output lines, tool results"""
    seen, opened, written, cmds, out, results = {}, set(), set(), [], set(), 0
    for f in [path] + glob.glob(glob.escape(path[:-6]) + "/subagents/**/*.jsonl", recursive=True):
        uses = {}
        for line in open(f, encoding="utf-8", errors="replace"):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            a = d.get("attachment") or {}
            got = (a.get("content") or {}).get("file") if a.get("type") == "file" and isinstance(a.get("content"), dict) else None
            if got and got.get("filePath"):                                      # came in with the prompt as @file
                p = os.path.realpath(got["filePath"])
                opened.add(p)
                seen.setdefault(p, set()).update(range(got.get("startLine", 1), got.get("startLine", 1) + got.get("numLines", 0)))
            blocks = (d.get("message") or {}).get("content")
            for b in blocks if isinstance(blocks, list) else []:
                if b.get("type") == "tool_use":
                    uses[b["id"]] = (b["name"], b.get("input") or {}, d.get("cwd") or "")
                    if b["name"] == "Bash":
                        cmds.append(str((b.get("input") or {}).get("command", "")))
                elif b.get("type") == "tool_result":
                    results += 1
                    name, arg, cwd = uses.get(b.get("tool_use_id"), ("", {}, ""))
                    p = os.path.realpath(os.path.join(cwd, str(arg.get("file_path", ""))))
                    text = text_of(b.get("content"))
                    if name == "Bash":
                        out.update(y.strip() for x in text.split("\n") for y in (x, LEAD.sub("", x, count=1)))
                    elif b.get("is_error"):
                        continue
                    elif name == "Read":
                        opened.add(p)
                        seen.setdefault(p, set()).update(int(m[1]) for m in map(NUM.match, text.split("\n")) if m)
                    elif name == "Write":
                        written.add(p)
    return seen, opened, written, cmds, out, results


def judge(folder, name, s):
    seen, opened, written, cmds, out, _ = s
    p = os.path.realpath(os.path.join(folder, name))
    raw = open(p, "rb").read()
    if p in written:
        return "written", "the agent wrote it"
    if not raw.strip():
        return "empty", ""
    if b"\0" in raw:
        return ("whole", "not text: opened, that is all this can say") if p in opened else ("no trace", "not text")
    rows = [(i, x.strip()) for i, x in enumerate(raw.decode("utf-8", "replace").split("\n"), 1) if x.strip()]
    by_read = {i for i, _ in rows if i in seen.get(p, ())}
    by_shell = {i for i, x in rows if x in out}
    n, both = len(rows), len(by_read | by_shell)
    if both == n:
        return "whole", "" if len(by_read) == n else "shown by a shell command" if not by_read else "Read and shell together"
    if by_read:
        return "part", f"{both} of {n} lines"
    base = re.compile(r"(?<![\w.-])" + re.escape(os.path.basename(name)) + r"(?![\w-])")
    if any(base.search(c) for c in cmds):
        return "unclear", f"named in a command; {both} of {n} lines came back"
    return "no trace", f"{both} of {n} lines came back from other commands" if both else ""


def main():
    if len(sys.argv) not in (2, 3) or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if sys.argv[1:] in (["-h"], ["--help"]) else 2
    folder = os.path.realpath(sys.argv[1])
    home = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    found = sys.argv[2:] or sorted(glob.glob(f"{glob.escape(home)}/projects/{re.sub('[^A-Za-z0-9]', '-', folder)}/*.jsonl"), key=os.path.getmtime)
    if not os.path.isdir(folder) or not found or not os.path.isfile(found[-1]):
        print(f"no such folder, or no session for it: {folder}", file=sys.stderr)
        return 2
    s = read_session(found[-1])
    print(f"session {found[-1]}")
    if not s[5]:
        print("no tool results in it: nothing to judge")
        return 22
    names = files_in(folder)
    got = {}
    for n in names:
        kind, note = judge(folder, n, s)
        got.setdefault(kind, []).append(n)
        print(f"{kind:9} {n}" + (f"   ({note})" if note else ""))
    print(f"{len(names)} files: " + ", ".join(f"{len(v)} {k}" for k, v in sorted(got.items())))
    if "part" in got or "no trace" in got:
        return 20
    return 21 if "unclear" in got else 0


if __name__ == "__main__":
    sys.exit(main())
