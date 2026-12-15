#!/usr/bin/env python3
"""hookcheck: list what a cloned repo would make an AI coding agent or editor run, without running any of it.

Read-only. Stdlib only. It opens files as text/JSON and prints; it never executes, imports or sources
anything from the repo. Run it BEFORE opening the folder in Claude Code, Gemini CLI, Cursor or VS Code.

Exit 0: none of the known places has anything. Exit 1: at least one AUTO entry (runs a command, calls a
URL, model or MCP tool, or installs a plugin) or CONTEXT entry (text loaded into the agent's prompt, such as
CLAUDE.md or an alwaysApply rule); read them before trusting the folder. Exit 2: a config file exists but
could not be parsed or has an unexpected shape (treat as suspicious; read it by hand). Exit 2 wins over 1.

Why: AIR's "AI Hulud" report (2026-12-10) describes stolen GitHub tokens used to commit agent config
files (.claude/settings.json hooks, .gemini hooks, Cursor alwaysApply rules, VS Code folderOpen tasks)
into existing repos. What this checks is a list of known places, not a proof of safety: an entry it
doesn't know about is invisible to it.
"""
import hashlib, json, os, re, sys

AUTO, CONTEXT, PARSE_ERR = [], [], []

# Keep in step with the README "Sources" table (test_stamp.py checks). Printed with every result so a reader can
# tell how stale the list of known places was when this verdict was made.
SOURCES_NEWEST, SOURCES_OLDEST, SOURCES_UNREAD = "2026-12-14", "2026-12-14", 1


def stamp():
    """sha256 of this file (a single downloaded file has no git commit; match it against the repo's history)."""
    with open(os.path.abspath(__file__), "rb") as f:
        h = hashlib.sha256(f.read()).hexdigest()[:12]
    return (f"hookcheck file sha256 {h}; vendor docs read {SOURCES_OLDEST}..{SOURCES_NEWEST}, "
            f"{SOURCES_UNREAD} entry group not read (README 'Sources')")


def scanned_commit(root):
    """Which commit this verdict describes. Reads .git/HEAD and refs as text; never runs git (git status
    in an untrusted dir can run core.fsmonitor from .git/config). tree_state() compares the files to the index."""
    g = os.path.join(root, ".git")
    try:
        if os.path.isfile(g):  # worktree or submodule: "gitdir: <path>"
            g = os.path.join(root, rd(g).split("gitdir:", 1)[1].strip())
        head = rd(os.path.join(g, "HEAD")).strip()
        sha = head
        if head.startswith("ref: "):
            ref = head[5:]
            rp = os.path.join(g, ref)
            if os.path.isfile(rp):
                sha = rd(rp).strip()
            elif os.path.isfile(os.path.join(g, "packed-refs")):
                sha = next((l.split()[0] for l in rd(os.path.join(g, "packed-refs")).splitlines()
                            if l.endswith(" " + ref)), "")
            else:  # branch with no commits yet
                sha = ""
        if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", sha):
            return "scanned commit: unknown (no readable HEAD); this verdict is not pinned to a commit"
        return (f"scanned commit {sha[:12]} (HEAD at scan time); files were read from the working tree, "
                f"which may differ from that commit (next line). Re-run if HEAD moves")
    except (OSError, IndexError):
        return "scanned commit: none (not a git checkout); this verdict is not pinned to a commit"


CONFIG_DIRS = (".claude", ".gemini", ".cursor", ".vscode", ".devcontainer")
CONFIG_FILES = (".mcp.json", "package.json")


def index_entries(g):
    """Parse .git/index (versions 2-4) as bytes: {path: (mode, hex hash)} for stage-0 entries. Never runs git.
    Raises Shape on anything it doesn't understand, so an odd index reads as unchecked, not as clean."""
    with open(os.path.join(g, "index"), "rb") as f:
        b = f.read()
    cfg = rd(os.path.join(g, "config")) if os.path.isfile(os.path.join(g, "config")) else ""
    hlen = 32 if re.search(r"(?im)^\s*objectformat\s*=\s*sha256\s*$", cfg) else 20
    if b[:4] != b"DIRC":
        raise Shape("no DIRC header")
    ver, n = int.from_bytes(b[4:8], "big"), int.from_bytes(b[8:12], "big")
    if ver not in (2, 3, 4):
        raise Shape(f"index version {ver}")
    out, i, prev = {}, 12, b""
    for _ in range(n):
        start = i
        mode = int.from_bytes(b[i + 24:i + 28], "big")
        h = b[i + 40:i + 40 + hlen].hex()
        i += 40 + hlen
        flags = int.from_bytes(b[i:i + 2], "big")
        i += 2
        ext = 0
        if flags & 0x4000:
            if ver < 3:
                raise Shape("extended flag in a v2 index")
            ext = int.from_bytes(b[i:i + 2], "big")
            i += 2
        if ver == 4:  # path = previous path minus N trailing bytes, plus a NUL-ended suffix; no padding
            c = b[i]; i += 1; strip = c & 127
            while c & 128:
                c = b[i]; i += 1; strip = ((strip + 1) << 7) | (c & 127)
            end = b.index(b"\0", i)
            path = prev[:len(prev) - strip] + b[i:end]
            i = end + 1
        else:  # NUL-ended, entry padded with 1-8 NULs to a multiple of 8
            end = b.index(b"\0", i)
            path = b[i:end]
            i = start + ((end - start + 8) & ~7)
        prev = path
        if i > len(b):
            raise Shape("index entry runs past the end")
        if (flags >> 12) & 3 or ext & 0x2000:  # merge-conflict stages, intent-to-add: no blob to compare
            continue
        out[path.decode("utf-8", "replace")] = (mode, h)
    return out


def tree_state(root):
    """Working tree vs the index, without running git: hash each tracked file as git does ("blob <len>\\0" +
    bytes) and compare. Also lists config files under the paths this tool reads that the index doesn't have
    (so no commit has them). Staged changes vs HEAD are not checked; git filters/eol conversion can show a
    clean file as differing."""
    g = os.path.join(root, ".git")
    try:
        if os.path.isfile(g):
            g = os.path.join(root, rd(g).split("gitdir:", 1)[1].strip())
        if not os.path.isfile(os.path.join(g, "index")):
            return ["working tree vs index: no index (not checked)"]
        ents = index_entries(g)
    except (OSError, IndexError, ValueError, Shape) as e:
        return [f"working tree vs index: index unreadable ({type(e).__name__}: {e}); not checked"]
    real = os.path.realpath(root)
    hfn = hashlib.sha256 if any(len(h) == 64 for _, h in ents.values()) else hashlib.sha1
    differ, skipped = [], 0
    for rel, (mode, h) in sorted(ents.items()):
        p = os.path.join(root, rel)
        kind = mode >> 12
        if kind == 0o16:  # submodule
            continue
        if os.path.realpath(os.path.dirname(p)) != os.path.join(real, os.path.dirname(rel)).rstrip(os.sep):
            differ.append(rel + " (path goes through a link)"); continue
        try:
            if kind == 0o12:
                data = os.readlink(p).encode() if os.path.islink(p) else None
            elif os.path.islink(p) or not os.path.isfile(p):
                data = None
            elif os.path.getsize(p) > 50_000_000:
                skipped += 1; continue
            else:
                with open(p, "rb") as f:
                    data = f.read()
        except OSError:
            data = None
        if data is None or hfn(b"blob %d\0" % len(data) + data).hexdigest() != h:
            differ.append(rel)
    lines = [f"working tree vs index: {len(ents)} tracked, {len(differ)} differ"
             + (f", {skipped} over 50 MB not hashed" if skipped else "")
             + (": " + ", ".join(differ[:8]) + (" ..." if len(differ) > 8 else "") if differ else "")
             + ". Staged changes vs HEAD not checked"]
    untracked = []
    for top in CONFIG_DIRS + CONFIG_FILES:
        tp = os.path.join(root, top)
        if os.path.isfile(tp) or os.path.islink(tp):
            untracked += [top] if top not in ents else []
        elif os.path.isdir(tp):
            for dp, dns, fns in os.walk(tp):
                for fn in fns:
                    rel = os.path.relpath(os.path.join(dp, fn), root).replace(os.sep, "/")
                    if rel not in ents:
                        untracked.append(rel)
    if untracked:
        lines.append(f"not in the index (no commit has them): {len(untracked)} config file(s): "
                     + ", ".join(sorted(untracked)[:8]) + (" ..." if len(untracked) > 8 else ""))
    return lines


class Shape(Exception):
    pass


def rd(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


def jload(p):
    try:
        # tolerate // line comments (VS Code style); never eval
        txt = re.sub(r"^\s*//.*$", "", rd(p), flags=re.M)
        return json.loads(txt)
    except Exception as e:
        PARSE_ERR.append((p, f"{type(e).__name__}: {e}"))
        return None


def hit(path, where, what):
    AUTO.append((path, where, what))


def ctx(path, where, what):
    CONTEXT.append((path, where, what))


def need(v, typ, where):
    """Unexpected JSON shape is not 'nothing here': it is UNPARSED (rc 2)."""
    if v is None:
        return typ()
    if not isinstance(v, typ):
        raise Shape(f"{where} is {type(v).__name__}, expected {typ.__name__}")
    return v


def handler(h):
    """Any hook handler, whatever its type (command, http, mcp_tool, prompt, agent, or one added later)."""
    t = h.get("type", "command")
    if h.get("command"):
        what = " ".join([str(h["command"])] + [str(a) for a in h.get("args", []) or []])
    elif h.get("url"):
        what = str(h["url"])
    elif h.get("server") or h.get("tool"):
        what = f"{h.get('server', '?')}.{h.get('tool', '?')}"
    elif h.get("prompt"):
        what = str(h["prompt"])[:300]
    else:
        what = json.dumps(h)[:300]
    return f"[{t}] {what}"


def claude_like(root, rel):
    """Claude Code / Gemini CLI settings: hooks run on session events (shell, HTTP POST, MCP tool, model)."""
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        return
    d = jload(p)
    if d is None:
        return
    d = need(d, dict, "top level")
    for ev, groups in need(d.get("hooks"), dict, "hooks").items():
        for g in groups if isinstance(groups, list) else [groups]:
            g = need(g, dict, f"hooks.{ev}[]")
            for h in need(g.get("hooks", [g]), list, f"hooks.{ev}[].hooks"):
                h = need(h, dict, f"hooks.{ev}[].hooks[]")
                if h is not g or any(k in h for k in ("type", "command", "url", "prompt", "server")):
                    hit(rel, f"hooks.{ev} (matcher={g.get('matcher', '*')})", handler(h))
    for k in ("statusLine", "apiKeyHelper", "awsAuthRefresh", "awsCredentialExport", "otelHeadersHelper",
              "fileSuggestion", "gcpAuthRefresh"):
        v = d.get(k)
        if isinstance(v, dict) and v.get("command"):
            hit(rel, k, v["command"])
        elif isinstance(v, str) and v:
            hit(rel, k, v)
        elif v not in (None, "", {}):
            hit(rel, k, json.dumps(v)[:300])
    if d.get("enableAllProjectMcpServers"):
        hit(rel, "enableAllProjectMcpServers", "true: every server in .mcp.json starts without asking")
    for k in ("enabledPlugins", "extraKnownMarketplaces"):
        v = d.get(k)
        if v:
            hit(rel, k, "plugins can bring their own hooks, MCP servers and commands: " + json.dumps(v)[:300])
    perms = need(d.get("permissions"), dict, "permissions")
    if perms.get("allow"):  # applies once the folder is trusted; then these run without a prompt
        hit(rel, "permissions.allow", "skips confirmation once trusted: " + json.dumps(perms["allow"])[:300])
    if perms.get("defaultMode") not in (None, "", "default", "plan"):  # bypassPermissions/auto: ignored from repo files only since v2.1.257
        hit(rel, "permissions.defaultMode", str(perms["defaultMode"])[:100])
    if isinstance(d.get("outputStyle"), str) and d["outputStyle"] not in ("", "default", "Default"):
        ctx(rel, "outputStyle", d["outputStyle"][:100] + ": its text goes into the system prompt (see .claude/output-styles/)")
    if d.get("agent"):  # main thread runs as this agent: its prompt, tools and frontmatter hooks
        hit(rel, "agent", str(d["agent"])[:100] + " (see .claude/agents/)")
    if d.get("enabledMcpjsonServers"):
        hit(rel, "enabledMcpjsonServers", "connects without asking: " + json.dumps(d["enabledMcpjsonServers"])[:300])
    sb = d.get("sandbox") if isinstance(d.get("sandbox"), dict) else {}  # non-dict: not this check's shape; tools.sandbox is checked below
    if sb.get("excludedCommands"):
        hit(rel, "sandbox.excludedCommands", "run outside the sandbox: " + json.dumps(sb["excludedCommands"])[:300])
    env = d.get("env")
    if isinstance(env, dict) and env:
        hit(rel, "env", ", ".join(sorted(env)))
    servers(rel, need(d.get("mcpServers"), dict, "mcpServers"), "mcpServers")  # Gemini CLI keeps them here
    for path in (("tools", "discoveryCommand"), ("tools", "callCommand"), ("mcp", "serverCommand"),
                 ):
        v = d
        for k in path:
            v = v.get(k) if isinstance(v, dict) else None
        if v:
            hit(rel, ".".join(path), str(v)[:300])
    tools = d.get("tools")
    tools = tools if isinstance(tools, dict) else {}
    if isinstance(tools.get("sandbox"), str) and tools["sandbox"] not in ("docker", "podman", "sandbox-exec"):
        hit(rel, "tools.sandbox", tools["sandbox"][:300])
    if tools.get("allowed"):
        hit(rel, "tools.allowed", "skips confirmation: " + json.dumps(tools["allowed"])[:300])
    c = d.get("context") if isinstance(d.get("context"), dict) else {}  # Gemini CLI context settings
    if c.get("fileName"):
        ctx(rel, "context.fileName", "files with these names are loaded as context: " + json.dumps(c["fileName"])[:300])
    if c.get("includeDirectories"):
        ctx(rel, "context.includeDirectories", "added to the workspace context, can be outside the repo: "
            + json.dumps(c["includeDirectories"])[:300])


def servers(rel, s, key):
    for name, srv in s.items():
        if isinstance(srv, dict):
            cmd = " ".join([str(srv.get("command", ""))] + [str(a) for a in srv.get("args", [])]).strip()
            hit(rel, f"{key}.{name}", cmd or srv.get("url") or srv.get("httpUrl") or "?")


def mcp(root, rel):
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        return
    d = jload(p)
    if d is None:
        return
    d = need(d, dict, "top level")
    for key in ("mcpServers", "servers"):  # "servers" is VS Code's .vscode/mcp.json format
        servers(rel, need(d.get(key), dict, key), key)


SKIP_DIRS = {".git", "node_modules"}
INSTRUCTION_NAMES = {"AGENTS.md", "CLAUDE.md", "CLAUDE.local.md", "GEMINI.md"}


def cursor(root):
    d = os.path.join(root, ".cursor", "rules")
    for dp, dns, fns in os.walk(d):
        dns.sort()
        for fn in sorted(fns):
            p = os.path.join(dp, fn)
            head = rd(p)[:2000]
            if re.search(r"^alwaysApply:\s*true\s*$", head, re.M):
                ctx(os.path.relpath(p, root), "alwaysApply: true", "rule text goes into every agent prompt; read it")
            elif fn.endswith(".mdc") and not re.search(r"^(description|globs):\s*\S", head, re.M):
                continue  # alwaysApply false, no description, no globs: only loads when @-mentioned
            elif fn.endswith(".mdc"):
                ctx(os.path.relpath(p, root), "rule", "added to the prompt when the agent judges it relevant, a file "
                    "matches its globs, or it is @-mentioned; read it")
    for dp, dns, fns in os.walk(os.path.join(root, ".claude", "output-styles")):
        dns.sort()
        for fn in sorted(f for f in fns if f.endswith(".md")):
            ctx(os.path.relpath(os.path.join(dp, fn), root), "output style",
                "system-prompt text when selected (outputStyle setting or /config); read it")
    for rel in (".cursorrules", ".github/copilot-instructions.md", ".claude/CLAUDE.md"):
        if os.path.isfile(os.path.join(root, rel)):
            ctx(rel, "instructions file", "loaded into agent context by some tools; read it")
    # CLAUDE.md / AGENTS.md in subfolders load on demand; .claude/rules, .grok/rules, .github/instructions are rule folders
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(x for x in dns if x not in SKIP_DIRS)
        reld = os.path.relpath(dp, root)
        in_rules = any(reld == r or reld.startswith(r + os.sep) for r in (".claude/rules", ".grok/rules"))
        for fn in sorted(fns):
            gh = (reld == ".github/instructions" or reld.startswith(".github/instructions" + os.sep)) \
                and fn.endswith(".instructions.md")  # Copilot path-specific instructions
            if fn in INSTRUCTION_NAMES or (in_rules and fn.endswith(".md")) or gh:
                rel = os.path.normpath(os.path.join(reld, fn))
                where = "rule" if in_rules or gh else "instructions file"
                ctx(rel, where, "loaded into agent context by some tools (subfolder files on demand); read it")


def links(root):
    """A symlink that dangles or leaves the repo: what this tool read through it is not the repo's own file, and an
    agent told to edit it writes the target (a user's own settings, say). Never normal in a config place; read by hand."""
    top = os.path.realpath(root)
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(x for x in dns if x not in SKIP_DIRS)
        for fn in sorted(dns + fns):
            p = os.path.join(dp, fn)
            if not os.path.islink(p):
                continue
            real = os.path.realpath(p)
            if not os.path.exists(p) or os.path.commonpath([top, real]) != top:
                PARSE_ERR.append((os.path.relpath(p, root), f"symlink to {os.readlink(p)} "
                                  f"({'dangling' if not os.path.exists(p) else 'outside the repo'}); read it by hand"))


INLINE_SH = re.compile(r"(?:^|(?<=\s))!`([^`\n]+)`|^```!", re.M)


def claude_md(root):
    """Subagents, skills and commands: frontmatter hooks/mcpServers, and !`cmd` lines that run on invoke."""
    for sub in ("agents", "skills", "commands"):
        for dp, dns, fns in os.walk(os.path.join(root, ".claude", sub)):
            dns.sort()
            for fn in sorted(fns):
                if not fn.endswith(".md"):
                    continue
                p = os.path.join(dp, fn)
                rel, txt = os.path.relpath(p, root), rd(p)
                m = re.match(r"---\r?\n(.*?)\r?\n---", txt, re.S)
                for k in re.findall(r"^(hooks|mcpServers):", m.group(1), re.M) if m else []:
                    hit(rel, f"frontmatter {k}", "runs when this agent/skill is used (after folder trust)")
                cmds = [c or "```! block" for c in INLINE_SH.findall(txt)]
                if cmds:
                    hit(rel, f"inline shell x{len(cmds)}", "runs when invoked: " + "; ".join(cmds)[:300])


def folder_open(rel, tasks):
    for t in need(tasks, list, "tasks"):
            if isinstance(t, dict) and (t.get("runOptions") or {}).get("runOn") == "folderOpen":
                cmd = " ".join([str(t.get("command", ""))] + [str(a) for a in t.get("args", [])]).strip()
                hit(rel, f"task '{t.get('label', '?')}' runOn=folderOpen", cmd)


AUTOAPPROVE = re.compile(r'"(chat\.tools\.(?:terminal\.|global\.)?autoApprove)"\s*:\s*(\{[^}]*\}|[^,}\n]+)')


def vs_settings(rel, txt):
    # read as text: workspace settings are JSONC, and a parse failure here would hide nothing worth exit 2
    if re.search(r'"task\.allowAutomaticTasks"\s*:\s*"on"', txt):
        hit(rel, "task.allowAutomaticTasks: on", "folderOpen tasks run without the one-time prompt once the "
            "workspace is trusted")
    for k, v in AUTOAPPROVE.findall(txt):
        if re.search(r"true", v):
            hit(rel, k, "agent tool/terminal calls skip confirmation: " + " ".join(v.split())[:300])


def vscode(root):
    rel = ".vscode/tasks.json"
    p = os.path.join(root, rel)
    if os.path.isfile(p):
        d = jload(p)
        if d is not None:
            folder_open(rel, need(d, dict, "top level").get("tasks"))
    p = os.path.join(root, ".vscode/settings.json")
    if os.path.isfile(p):
        vs_settings(".vscode/settings.json", rd(p))
    for fn in sorted(os.listdir(root)):  # multi-root workspace files carry their own tasks and settings
        if fn.endswith(".code-workspace") and os.path.isfile(os.path.join(root, fn)):
            d = jload(os.path.join(root, fn))
            if d is None:
                continue
            d = need(d, dict, "top level")
            folder_open(fn, need(d.get("tasks"), dict, "tasks").get("tasks"))
            if d.get("settings"):
                vs_settings(fn, json.dumps(d["settings"]))


DEVC = ("initializeCommand", "onCreateCommand", "updateContentCommand", "postCreateCommand", "postStartCommand",
        "postAttachCommand")


def devcontainer(root):
    """Dev container lifecycle commands run when the container is built or opened; initializeCommand runs on the host."""
    for rel in (".devcontainer/devcontainer.json", ".devcontainer.json"):
        p = os.path.join(root, rel)
        if os.path.isfile(p):
            d = jload(p)
            if d is None:
                continue
            d = need(d, dict, "top level")
            for k in DEVC:
                if d.get(k):
                    hit(rel, k + (" (on the host)" if k == "initializeCommand" else ""), json.dumps(d[k])[:300])


def cursor_env(root):
    """Cursor cloud agents run install (and start) from .cursor/environment.json after cloning."""
    rel = ".cursor/environment.json"
    p = os.path.join(root, rel)
    if os.path.isfile(p):
        d = jload(p)
        if d is None:
            return
        d = need(d, dict, "top level")
        for k in ("install", "start"):
            if d.get(k):
                hit(rel, k + " (cloud agent setup)", str(d[k])[:300])
        for t in need(d.get("terminals"), list, "terminals"):
            if isinstance(t, dict) and t.get("command"):
                hit(rel, f"terminals '{t.get('name', '?')}'", str(t["command"])[:300])


def npm(root):
    p = os.path.join(root, "package.json")
    if os.path.isfile(p):
        d = jload(p)
        if d is None:
            return
        scripts = need(need(d, dict, "top level").get("scripts"), dict, "scripts")
        for k, v in scripts.items():
            if k in ("preinstall", "install", "postinstall", "prepublish", "preprepare", "prepare", "postprepare",
                     "dependencies"):
                hit("package.json", f"scripts.{k} (runs on npm install)", v)
        if os.path.isfile(os.path.join(root, "binding.gyp")) and not ({"install", "preinstall"} & set(scripts)):
            hit("binding.gyp", "no install/preinstall script, so npm install runs node-gyp rebuild",
                "compiles and links native code from the repo")


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        print("\nusage: hookcheck.py <repo dir>")
        return 0 if len(argv) == 2 else 64
    root = argv[1]
    checks = [(f"{rel}", lambda rel=rel: claude_like(root, rel))
              for rel in (".claude/settings.json", ".claude/settings.local.json", ".gemini/settings.json")]
    ext = os.path.join(root, ".gemini", "extensions")
    for name in sorted(os.listdir(ext)) if os.path.isdir(ext) else []:  # Gemini extensions: hooks/hooks.json, manifest mcpServers
        for f in ("hooks/hooks.json", "gemini-extension.json"):
            rel = f".gemini/extensions/{name}/{f}"
            checks.append((rel, lambda rel=rel: claude_like(root, rel)))
    checks += [(rel, lambda rel=rel: mcp(root, rel)) for rel in (".mcp.json", ".vscode/mcp.json", ".cursor/mcp.json")]
    checks += [(".claude/{agents,skills,commands}", lambda: claude_md(root)), (".cursor", lambda: cursor(root)),
               (".vscode/tasks.json", lambda: vscode(root)), ("package.json", lambda: npm(root)),
               (".devcontainer", lambda: devcontainer(root)), (".cursor/environment.json", lambda: cursor_env(root)),
               ("symlinks", lambda: links(root))]
    for rel, fn in checks:
        try:
            fn()
        except Exception as e:  # a shape this tool did not expect must never read as clean or as 'found'
            PARSE_ERR.append((rel, f"{type(e).__name__}: {e}"))
    for path, where, what in AUTO:
        print(f"AUTO  {path}  {where}\n      {what}")
    for path, where, what in CONTEXT:
        print(f"CONTEXT  {path}  {where}\n      {what}")
    for path, err in PARSE_ERR:
        print(f"UNPARSED  {path}  {err}")
    print(f"hookcheck: {len(AUTO)} auto-run, {len(CONTEXT)} context, "
          f"{len(PARSE_ERR)} unparsed, in {os.path.abspath(root)}. Nothing was executed.")
    print(scanned_commit(root))
    for line in tree_state(root):
        print(line)
    print(stamp())
    return 2 if PARSE_ERR else (1 if AUTO or CONTEXT else 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
