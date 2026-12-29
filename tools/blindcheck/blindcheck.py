"""What had your Claude Code sub-agent read when it gave its verdict? Reads the session's own files, sends nothing.

    python3 blindcheck.py                       the sub-agents of the newest session in this folder
    python3 blindcheck.py --word backslash      did this word reach any of them? (repeat --word for more)
    python3 blindcheck.py --session ID          another session, from any folder
    python3 blindcheck.py --task                print each task whole, not only its start

Exit 0: with --word, none of the words reached a sub-agent; without, the list was printed.
Exit 20: a word reached one. Exit 22: can't say (no session, no sub-agent, or something I can't read, a locked folder too).
"""
import argparse, json, os, re, sys, time
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
KIND = {"User": "yours", "Project": "project", "Local": "local", "AutoMem": "memory index", "Managed": "managed"}
STARTED = {"environment", "session_context", "instructions"}   # one of these is there when the start was recorded

NUMBER = re.compile(r"^\s*\d+(?:\t|\u2192|[:-])", re.M)   # Read and Grep put a line number before each line


def texts(x):
    """Every string inside a value."""
    if isinstance(x, str): yield x
    elif isinstance(x, list):
        for y in x: yield from texts(y)
    elif isinstance(x, dict):
        for y in x.values(): yield from texts(y)


def read(path):
    """One sub-agent: ([(where it came from, text)], facts, [what I couldn't read])"""
    came, unread, calls, fact = [], [], {}, {"files": [], "opened": [], "git": False, "skills": 0, "started": False, "answered": False}
    first = True
    for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").split("\n"), 1):
        if not line.strip(): continue
        try: d = json.loads(line)
        except ValueError: unread.append(f"line {n} of its transcript"); continue
        a, m = d.get("attachment"), d.get("message")
        if d.get("type") == "attachment" and isinstance(a, dict):
            kind = a.get("type")
            fact["started"] |= kind in STARTED
            if kind == "instructions":
                for f in a.get("files", []):
                    where = f"{f.get('path')} ({KIND.get(f.get('type'), f.get('type'))})"
                    fact["files"].append(f"{where}, {len(f.get('content', ''))} characters")
                    came.append((where + ", given at the start", f.get("content", "")))
                continue
            if kind == "session_context": fact["git"] |= bool((a.get("context") or {}).get("gitStatus"))
            if kind == "skill_listing": fact["skills"] = a.get("skillCount") or len(a.get("names") or [])
            if kind == "nested_memory":
                where = f"{a.get('path') or a.get('displayPath')}, given when it opened something nearby"
                fact["files"].append(where)
                came.append((where, "\n".join(texts(a))))
                continue
            name = {"session_context": "git status", "skill_listing": "the list of skills", "prompt_snapshot": "its system prompt"}.get(kind, f"a note from Claude Code ({kind})")
            came.append((name, "\n".join(texts({k: v for k, v in a.items() if k != "type"}))))
        elif d.get("type") == "user" and isinstance(m, dict):
            blocks = m.get("content")
            blocks = [{"type": "text", "text": blocks}] if isinstance(blocks, str) else blocks or []
            for b in blocks:
                if b.get("type") == "tool_result":
                    inner, where = b.get("content"), "the result of " + calls.get(b.get("tool_use_id"), "a tool")
                    for c in inner if isinstance(inner, list) else [{"type": "text", "text": inner or ""}]:
                        if c.get("type") in ("text", "tool_reference"):
                            t = "\n".join(texts(c))
                            came += [(where, t), (where, NUMBER.sub("", t))]
                        else: unread.append(f"a {c.get('type')} in {where}")
                elif b.get("type") == "text":
                    came.append(("its task" if first else "a later message", b.get("text", "")))
                    if first: fact["task"], first = b.get("text", ""), False
                else: unread.append(f"a {b.get('type')} in a message to it")
        elif d.get("type") == "assistant" and isinstance(m, dict):
            for b in m.get("content") or []:
                if b.get("type") == "tool_use":
                    i = b.get("input") or {}
                    what = str(i.get("file_path") or i.get("command") or i.get("pattern") or i.get("url") or i.get("query") or i.get("prompt") or "")
                    calls[b.get("id")] = f"{b.get('name')} {' '.join(what.split())[:100]}".strip()
                    fact["opened"].append(calls[b.get("id")])
                elif b.get("type") == "text": fact["answered"] = True
    return came, fact, unread


def shut(folder):
    """The first folder on the way there, itself included, that is there and can't be opened."""
    return next((f for f in [*reversed(folder.parents), folder] if f.is_dir() and not os.access(f, os.X_OK | (os.R_OK if f == folder else 0))), None)


def session(wanted):
    if wanted:
        if not re.fullmatch(r"[\w-]+", wanted): return None
        found = list(ROOT.glob(f"*/{wanted}.jsonl"))
    else:
        found = list((ROOT / re.sub(r"[^A-Za-z0-9]", "-", os.getcwd())).glob("*.jsonl"))
    return max(found, key=lambda p: p.stat().st_mtime, default=None)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--word", action="append", default=[], help="upper and lower case count as the same")
    p.add_argument("--session")
    p.add_argument("--task", action="store_true", help="print each task whole, not only its start")
    o = p.parse_args()
    if any(not w.strip() for w in o.word): p.error("--word is empty")
    s = session(o.session)
    if not s:
        places = [ROOT] if o.session else [ROOT, ROOT / re.sub(r"[^A-Za-z0-9]", "-", os.getcwd())]
        if o.session and not shut(ROOT) and ROOT.is_dir(): places += sorted(ROOT.iterdir())
        for f in dict.fromkeys(filter(None, map(shut, places))): print(f"  UNREAD   the folder {f}: no permission")
        print(f"CAN'T SAY: no session {o.session or 'of this folder'} under {ROOT}"); return 22
    print(f"session {s.stem}, last written {time.strftime('%Y-%m-%d %H:%M', time.localtime(s.stat().st_mtime))}")
    agents, closed = [], []
    for folder, _, names in os.walk(s.parent / s.stem / "subagents", onerror=lambda e: isinstance(e, FileNotFoundError) or closed.append(e)):
        agents += [Path(folder, n) for n in names if n.startswith("agent-") and n.endswith(".jsonl")]
    for e in closed: print(f"  UNREAD   the folder {e.filename}: {e.strerror}")
    agents.sort(key=lambda f: f.stat().st_mtime if os.access(f, os.F_OK) else 0)
    if not agents:
        print("CAN'T SAY: " + ("I can't open that folder" if closed else "it started no sub-agent, or kept no record of one")); return 22
    hit, blur = False, bool(closed)
    for f in agents:
        try: meta = json.loads(f.with_name(f.stem + ".meta.json").read_text(encoding="utf-8"))
        except (OSError, ValueError): meta = {}
        print(f"\n{meta.get('agentType', 'unknown kind')}: {meta.get('description') or f.stem}")
        try: came, fact, unread = read(f)
        except OSError as e: print(f"  UNREAD   its transcript: {e.strerror}"); blur = True; continue
        if not fact["started"]: unread.append("what it was given at the start (not recorded)")
        if not fact["answered"]: unread.append("its answer (none yet)")
        for x in fact["files"]: print("  given   ", x)
        if fact["started"] and not fact["files"]: print("  given    no CLAUDE.md, rule or memory index")
        print(f"  given    git status: {'yes' if fact['git'] else 'no'}; skills listed: {fact['skills']}")
        task = " ".join(fact.get("task", "").split())
        if o.task: print("  task     " + fact.get("task", "").strip().replace("\n", "\n           "))
        elif task: print(f"  task     {task[:160]}" + (f"... ({len(task)} characters, --task shows it whole)" if len(task) > 160 else ""))
        for x in fact["opened"]: print("  did     ", x)
        for w in o.word:
            places = list(dict.fromkeys(where for where, text in came if " ".join(w.split()).casefold() in " ".join(text.split()).casefold()))
            hit |= bool(places)
            for x in places: print(f'  REACHED  "{w}" is in {x}')
            if not places: print(f'  "{w}" is in nothing I could read')
        for x in dict.fromkeys(unread): print("  UNREAD  ", x)
        blur |= bool(unread)
    if hit: return 20
    return 22 if blur else 0


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding="utf-8", errors="backslashreplace")      # Windows has another default, and half a character can't be printed
    sys.exit(main())
