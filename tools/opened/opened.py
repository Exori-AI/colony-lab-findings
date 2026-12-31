#!/usr/bin/env python3
"""Which files in a folder did a Claude Code session open? Reads the session's own transcript, not what the agent said.

Usage: opened.py <folder> [<session.jsonl> | --last]
Without a session it takes the only one started in that folder. If there are more it stops; --last takes the one last written to.
A line counts as shown if a Read result or an Edit had its text, or if the same text came back from a shell command.
A text that stands in the file five times has to come back five times.
Exit: 0 every file shown whole (or empty, or written by the agent); 20 some file only in part or with no trace;
      21 nothing worse than "unclear" (named in a command, not seen whole); 22 no tool results or no files to judge; 2 usage;
      23 a file or a subfolder couldn't be read, and no file is part or no trace."""
import collections, glob, json, os, re, subprocess, sys, time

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


def locked(folder):
    """Subfolders that can't be listed or entered: files_in() doesn't see what is in them, and git's list drops it too."""
    bad = []
    for d, sub, _ in os.walk(folder):
        for s in list(sub):
            p = os.path.join(d, s)
            if s in (".git", "node_modules", "__pycache__"):
                sub.remove(s)
            elif not os.path.islink(p) and not os.access(p, os.R_OK | os.X_OK):
                sub.remove(s)
                if subprocess.run(["git", "-C", folder, "check-ignore", "-q", p], capture_output=True).returncode != 0:
                    bad.append(os.path.relpath(p, folder))
    return sorted(bad)


def text_of(content):
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text")


def blocks_of(d):
    c = (d.get("message") or {}).get("content")
    return [b for b in c if isinstance(b, dict)] if isinstance(c, list) else []


def read_session(path, late=False):
    """late: only what the main agent was shown after the last compaction, or before it in a message the compaction kept word for word.
    -> {file: {line number: text}}, {file: edited-in lines}, files opened, files written, (command, cwd), shell output lines, times of compactions, broken lines, tool results"""
    seen, edits, opened, written, cmds, out, shrunk, broken, results = {}, {}, set(), set(), [], collections.Counter(), [], 0, 0
    kept = None
    if late:
        for line in open(path, encoding="utf-8", errors="replace"):
            if '"compact_boundary"' in line:
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if d.get("subtype") == "compact_boundary":
                    m = (d.get("compactMetadata") or {}).get("preservedMessages") or {}
                    kept, last = set(m.get("allUuids") or m.get("uuids") or []), d.get("uuid") or d.get("timestamp")
    for f in [path] + ([] if late else glob.glob(glob.escape(path[:-6]) + "/subagents/**/*.jsonl", recursive=True)):
        uses = {}
        for line in open(f, encoding="utf-8", errors="replace"):
            try:
                d = json.loads(line)
            except ValueError:
                broken += bool(line.strip())
                continue
            if f == path and d.get("subtype") == "compact_boundary":
                shrunk.append(str(d.get("timestamp") or "an unknown time"))
                if late and (d.get("uuid") or d.get("timestamp")) == last:
                    kept = None                                                  # from here on everything counts
            if kept is not None and d.get("uuid") not in kept:
                uses.update((b["id"], (b["name"], b.get("input") or {}, d.get("cwd") or "")) for b in blocks_of(d) if b.get("type") == "tool_use")
                continue
            a = d.get("attachment") or {}
            got = (a.get("content") or {}).get("file") if a.get("type") == "file" and isinstance(a.get("content"), dict) else None
            if got and got.get("filePath"):                                      # came in with the prompt as @file
                p = os.path.realpath(got["filePath"])
                opened.add(p)
                seen.setdefault(p, {}).update((i, x.strip()) for i, x in enumerate((got.get("content") or "").split("\n"), got.get("startLine", 1)))
            for b in blocks_of(d):
                if b.get("type") == "tool_use":
                    uses[b["id"]] = (b["name"], b.get("input") or {}, d.get("cwd") or "")
                    if b["name"] == "Bash":
                        cmds.append((str((b.get("input") or {}).get("command", "")), d.get("cwd") or ""))
                elif b.get("type") == "tool_result":
                    results += 1
                    name, arg, cwd = uses.get(b.get("tool_use_id"), ("", {}, ""))
                    p = os.path.realpath(os.path.join(cwd, str(arg.get("file_path", ""))))
                    text = text_of(b.get("content"))
                    if name == "Bash":
                        out.update(y for x in text.split("\n") for y in {x.strip(), LEAD.sub("", x, count=1).strip(), x[x[:1] == "+":].strip()})   # "+": a diff
                    elif b.get("is_error"):
                        continue
                    elif name == "Read":
                        opened.add(p)
                        seen.setdefault(p, {}).update((int(m[1]), x[m.end():].strip()) for x in text.split("\n") for m in [NUM.match(x)] if m)
                    elif name == "Edit":
                        edits.setdefault(p, collections.Counter()).update(x.strip() for x in str(arg.get("new_string", "")).split("\n"))
                    elif name == "Write":
                        written.add(p)
    return seen, edits, opened, written, cmds, out, shrunk, broken, results


def named(p, cmds):
    """Is this file named in a command? "a/config.py" isn't b/config.py, and after "cd a" neither is "config.py"."""
    base = re.compile(r"[^\s'\"=;|&()<>`]*(?<![\w.-])" + re.escape(os.path.basename(p)) + r"(?![\w-]|\.\w)")
    for c, cwd in cmds:
        dirs = [cwd]
        for m in re.finditer(r"\bcd\s+(['\"]?)([^'\";&|\n]+)\1", c):
            dirs.append(os.path.join(dirs[-1], m[2].strip()))
        for m in base.finditer(c):
            real = [os.path.realpath(os.path.join(d, m[0])) for d in dirs]
            real = [x for x in real if os.path.isfile(x)]
            if p in real or not real:
                return True
    return False


def judge(folder, name, s):
    seen, edits, opened, written, cmds, out, *_ = s
    p = os.path.realpath(os.path.join(folder, name))
    try:
        raw = open(p, "rb").read()
    except OSError as e:
        return "unread", f"this tool can't open it: {type(e).__name__}"
    if p in written:
        return "written", "the agent wrote it"
    if not raw.strip():
        return "empty", ""
    if b"\0" in raw:
        return ("whole", "not text: opened, that is all this can say") if p in opened else ("no trace", "not text")
    rows = [(i, x.strip()) for i, x in enumerate(raw.decode("utf-8-sig", "replace").split("\n"), 1) if x.strip()]
    mine = seen.get(p, {})
    by_read = {i for i, x in rows if mine.get(i) == x}
    left = collections.Counter(x for i, x in mine.items() if i not in by_read) + edits.get(p, collections.Counter())
    by_shell, back = set(), out.copy()
    for pool, hit in ((left, by_read), (back, by_shell)):                        # moved or edited lines first, then the shell
        for i, x in rows:
            if (i not in by_read or hit is by_shell) and pool[x] > 0:
                pool[x] -= 1
                hit.add(i)
    n, both = len(rows), len(by_read | by_shell)
    if both == n:
        return "whole", "" if len(by_read) == n else "shown by a shell command" if not by_read else "Read and shell together"
    if by_read:
        return "part", f"{both} of {n} lines"
    if named(p, cmds):
        return "unclear", f"named in a command; {both} of {n} lines came back"
    return "no trace", f"{both} of {n} lines came back from other commands" if both else ""


def main():
    if len(sys.argv) not in (2, 3) or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if sys.argv[1:] in (["-h"], ["--help"]) else 2
    folder = os.path.realpath(sys.argv[1])
    home = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    named_one = sys.argv[2:] not in ([], ["--last"])
    found = sys.argv[2:] if named_one else sorted(glob.glob(f"{glob.escape(home)}/projects/{re.sub('[^A-Za-z0-9]', '-', folder)}/*.jsonl"), key=os.path.getmtime)
    if not os.path.isdir(folder) or not found or not os.path.isfile(found[-1]):
        print(f"no such folder, or no session for it: {folder}", file=sys.stderr)
        return 2
    wrote = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(found[-1])))
    if len(found) > 1 and not sys.argv[2:]:
        print(f"{len(found)} sessions for this folder, so I won't pick one. Name the file, or add --last for {found[-1]}, written to {wrote}", file=sys.stderr)
        return 2
    s = read_session(found[-1])
    picked = "" if named_one else f", picked by me: last written to of {len(found)} for this folder, {wrote}"
    print(f"session {found[-1]}{picked}")
    if not s[-1]:
        print("no tool results in it: nothing to judge")
        return 22
    used = [os.path.relpath(p, folder) for p in s[2] | s[3] if p.startswith(folder + os.sep) and os.path.isfile(p)]
    names = sorted({*files_in(folder), *used})                                   # git may ignore a file the agent opened
    got, late, gone = {}, read_session(found[-1], late=True) if s[-3] else None, 0
    for n in names:
        kind, note = judge(folder, n, s)
        if late and kind == "whole" and judge(folder, n, late)[0] != "whole":
            gone += 1
            note += "; " * bool(note) + "not whole since the last compaction"
        got.setdefault(kind, []).append(n)
        print(f"{kind:9} {n}" + (f"   ({note})" if note else ""))
    for d in locked(folder):
        got.setdefault("unread", []).append(d)
        print(f"{'unread':9} {d}{os.sep}   (this tool can't open the folder, so its files aren't in the list)")
    if s[-3]:
        print(f"compacted {len(s[-3])} time(s), last at {s[-3][-1]}: a file shown before that may no longer be in the prompt")
        print(f"{gone} of {len(got.get('whole', []))} whole files weren't shown whole to the main agent after it: at most a part and the summary are left of them")
    if s[-2]:
        print(f"{s[-2]} broken line(s) in the session: what they held isn't counted, so a file here may have been opened after all")
    print(f"{len(names)} files: " + ", ".join(f"{len(v)} {k}" for k, v in sorted(got.items())))
    if not got:
        print("no files in this folder: nothing to judge")
        return 22
    if "part" in got or "no trace" in got:
        return 20
    return 23 if "unread" in got else 21 if "unclear" in got else 0


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding="utf-8", errors="backslashreplace")      # Windows has another default, and half a character can't be printed
    sys.exit(main())
