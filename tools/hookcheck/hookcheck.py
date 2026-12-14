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


# ---------------------------------------------------------------------------------------------------------------
# Tier 2 (opt-in, --tier2): files that make a TOOL run code when you do something ordinary in the folder (cd, any
# git command, submodule update, build, install, open in an editor). Same contract: report place + exact key, never
# judge the command, unknown shape = UNPARSED. Nothing here runs unless --tier2 is given.
TIER2 = []
# Keep in step with the README "Tier 2 sources" table (test_tier2.py checks). Printed only with --tier2.
SOURCES2_NEWEST, SOURCES2_OLDEST, SOURCES2_UNREAD = "2026-12-14", "2026-12-14", 9
T2_SKIP = SKIP_DIRS | {"target"}


def t2(path, key, trigger, what):
    TIER2.append((path, key, trigger, str(what)[:300]))


def t2_walk(root):
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(x for x in dns if x not in T2_SKIP)
        yield dp, os.path.relpath(dp, root), sorted(fns)


def t2_rel(reld, fn):
    return os.path.normpath(os.path.join(reld, fn))


def tload(p):
    """TOML via stdlib tomllib (Python 3.11+). Older Python: UNPARSED, never 'clean'."""
    try:
        import tomllib
    except ImportError:
        raise Shape("reading TOML needs Python 3.11+ (tomllib)")
    try:
        with open(p, "rb") as f:
            return tomllib.load(f)
    except Exception as e:
        raise Shape(f"{type(e).__name__}: {e}")


def jsonc(txt):
    """VS Code JSONC: // and /* */ comments outside strings, trailing commas. Never eval."""
    out, i, n = [], 0, len(txt)
    while i < n:
        c = txt[i]
        if c == '"':
            j = i + 1
            while j < n and txt[j] != '"':
                j += 2 if txt[j] == "\\" else 1
            out.append(txt[i:j + 1])
            i = j + 1
        elif txt.startswith("//", i):
            j = txt.find("\n", i)
            i = n if j < 0 else j
        elif txt.startswith("/*", i):
            j = txt.find("*/", i + 2)
            if j < 0:
                raise Shape("unterminated /* comment")
            i = j + 2
        else:
            out.append(c)
            i += 1
    return json.loads(re.sub(r",(\s*[}\]])", r"\1", "".join(out)))


def git_value(v):
    out, q, i = [], False, 0
    while i < len(v):
        c = v[i]
        if c == '"':
            q = not q
        elif c == "\\" and i + 1 < len(v):
            i += 1
            out.append({"n": "\n", "t": "\t", "b": "\b"}.get(v[i], v[i]))
        elif c in "#;" and not q:
            break
        else:
            out.append(c)
        i += 1
    if q:
        raise Shape(f"unterminated quote in {v[:80]!r}")
    return "".join(out).strip()


def git_config(txt):
    """git-config file syntax -> [(section, subsection, key, value)]; section/key lowercased, bare key = True."""
    out, sec, sub, lines, i = [], None, None, txt.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        i += 1
        while line.rstrip().endswith("\\") and i < len(lines):  # continuation
            line = line.rstrip()[:-1] + lines[i]
            i += 1
        s = line.strip()
        if not s or s[0] in "#;":
            continue
        m = re.match(r'\[\s*([A-Za-z0-9.-]+)(?:\s+"((?:[^"\\]|\\.)*)")?\s*\](.*)$', s)
        if m:
            sec, sub = m.group(1).lower(), m.group(2)
            if sub is None and "." in sec:  # deprecated [section.subsection]
                sec, sub = sec.split(".", 1)
            elif sub is not None:
                sub = re.sub(r"\\(.)", r"\1", sub)
            s = m.group(3).strip()
            if not s or s[0] in "#;":
                continue
        m = re.match(r"([A-Za-z][A-Za-z0-9-]*)\s*(?:=(.*))?$", s)
        if not m or sec is None:
            raise Shape(f"line {i}: {s[:80]!r} is not git-config syntax")
        out.append((sec, sub, m.group(1).lower(), True if m.group(2) is None else git_value(m.group(2))))
    return out


GIT_BOOL = {"true", "false", "yes", "no", "on", "off", "1", "0", ""}
GIT_HOOKS = {"applypatch-msg", "pre-applypatch", "post-applypatch", "pre-commit", "pre-merge-commit",
             "prepare-commit-msg", "commit-msg", "post-commit", "pre-rebase", "post-checkout", "post-merge",
             "pre-push", "pre-receive", "update", "proc-receive", "post-receive", "post-update",
             "reference-transaction", "push-to-checkout", "pre-auto-gc", "post-rewrite", "sendemail-validate",
             "fsmonitor-watchman", "p4-changelist", "p4-prepare-changelist", "p4-post-changelist", "p4-pre-submit",
             "post-index-change"}


def git_key(sec, sub, key, val):
    """(trigger, note) if this git-config key names a program git runs; None otherwise."""
    s = val if isinstance(val, str) else ""
    if (sec, key) == ("core", "fsmonitor"):
        return None if s.lower() in GIT_BOOL or val is True else ("git <any> (status, diff, add, commit...)", "")
    if (sec, key) == ("core", "hookspath"):
        return None if s in ("", "/dev/null") else ("git <any> that fires a hook (commit, checkout, merge, push...)",
                                                   "hooks are taken from this directory")
    if (sec, key) == ("core", "pager") or (sec == "pager" and sub is None and s.lower() not in GIT_BOOL):
        return ("git <any> that pages (log, diff, show...)", "") if s else None
    if (sec, key) in (("core", "editor"), ("sequence", "editor")):
        return ("git commit / tag / rebase -i", "") if s else None
    if (sec, key) in (("core", "sshcommand"), ("core", "gitproxy"), ("core", "askpass")) or \
            (sec, key) == ("credential", "helper"):
        return ("git fetch / pull / push", "") if s else None
    if sec == "remote" and key in ("uploadpack", "receivepack") and s:
        return ("git fetch / pull / push", "run locally for local-path remotes")
    if sec == "remote" and key in ("url", "pushurl") and s.startswith("ext::"):
        return ("git fetch / pull / push", "ext:: transport runs this command (needs protocol.ext.allow)")
    if (sec, key) == ("diff", "external") or (sec == "diff" and sub and key in ("textconv", "command")):
        return ("git diff / log -p / show", "driver used by .gitattributes diff=") if s else None
    if sec == "filter" and sub and key in ("clean", "smudge", "process") and s:
        return ("git checkout / add / status", "driver used by .gitattributes filter=")
    if sec == "merge" and sub and key == "driver" and s:
        return ("git merge / rebase / pull", "driver used by .gitattributes merge=")
    if sec == "gpg" and key in ("program", "defaultkeycommand") and s:
        return ("git commit / tag (signing), log --show-signature", "")
    if key == "path" and (sec == "include" or sec == "includeif") and s:
        return ("git <any>", "loads another config file; read it")
    if sec == "submodule" and key == "update" and s.startswith("!"):
        return ("git submodule update", "")
    return None


def t2_git(root):
    g = os.path.join(root, ".git")
    if os.path.isdir(g):
        for fn in ("config", "config.worktree"):
            p = os.path.join(g, fn)
            if os.path.isfile(p):
                rel = ".git/" + fn
                try:
                    entries = git_config(rd(p))
                except Shape as e:
                    PARSE_ERR.append((rel, f"Shape: {e}"))
                    continue
                for sec, sub, key, val in entries:
                    r = git_key(sec, sub, key, val)
                    if r:
                        name = f"{sec}.{sub}.{key}" if sub is not None else f"{sec}.{key}"
                        t2(rel, name, r[0], (r[1] + ": " if r[1] else "") + str(val))
        hd = os.path.join(g, "hooks")
        for fn in sorted(os.listdir(hd)) if os.path.isdir(hd) else []:
            if fn in GIT_HOOKS and os.path.isfile(os.path.join(hd, fn)):
                t2(".git/hooks/" + fn, "hook " + fn, "git <any> that fires this hook",
                   "a copied working tree carried its hooks (git clone never does)")
    p = os.path.join(root, ".gitmodules")
    if os.path.isfile(p):
        try:
            entries = git_config(rd(p))
        except Shape as e:
            PARSE_ERR.append((".gitmodules", f"Shape: {e}"))
            return
        for sec, sub, key, val in entries:
            if sec == "submodule" and key == "update" and isinstance(val, str) and val.startswith("!"):
                t2(".gitmodules", f"submodule.{sub}.update", "git submodule update",
                   "git documents '!command' as not allowed in .gitmodules; older git or a copied .git/config "
                   "may honour it: " + val)


def t2_direnv(root):
    for dp, reld, fns in t2_walk(root):
        if ".envrc" in fns:
            body = [x.strip() for x in rd(os.path.join(dp, ".envrc")).splitlines()]
            body = [x for x in body if x and not x.startswith("#")]
            if body:
                t2(t2_rel(reld, ".envrc"), "direnv .envrc", "cd into " + ("the repo" if reld == "." else reld) + " (once direnv allow'd)",
                   "bash, sourced by direnv: " + "; ".join(body))


CARGO_BUILD = ("rustc", "rustc-wrapper", "rustc-workspace-wrapper", "rustdoc")


def t2_cargo_config(rel, d):
    d = need(d, dict, "top level")
    b = need(d.get("build"), dict, "build")
    for k in CARGO_BUILD:
        if b.get(k):
            t2(rel, f"build.{k}", "build (cargo build / check / test)", b[k])
    for tname, tv in need(d.get("target"), dict, "target").items():
        tv = need(tv, dict, f"target.{tname}")
        for k, trig in (("runner", "cargo run / test / bench"), ("linker", "build (cargo build / test)")):
            if tv.get(k):
                t2(rel, f"target.{tname}.{k}", trig, json.dumps(tv[k]))
    h = need(d.get("host"), dict, "host")
    for k, v in h.items():
        if k == "linker" and v:
            t2(rel, "host.linker", "build (cargo build / test)", v)
        elif isinstance(v, dict) and v.get("linker"):
            t2(rel, f"host.{k}.linker", "build (cargo build / test)", v["linker"])
    if d.get("paths"):
        t2(rel, "paths", "build (cargo build / test)",
           "these local crates replace dependencies, build scripts included: " + json.dumps(d["paths"]))
    reg = need(d.get("registry"), dict, "registry")
    for k in ("credential-provider", "global-credential-providers"):
        if reg.get(k):
            t2(rel, f"registry.{k}", "install / build (fetching from an authenticated registry)", json.dumps(reg[k]))
    for name, rv in need(d.get("registries"), dict, "registries").items():
        if isinstance(rv, dict) and rv.get("credential-provider"):
            t2(rel, f"registries.{name}.credential-provider", "install / build (fetching from that registry)",
               json.dumps(rv["credential-provider"]))


def t2_cargo(root):
    for dp, reld, fns in t2_walk(root):
        if os.path.basename(dp) == ".cargo":
            for fn in ("config.toml", "config"):
                if fn in fns:
                    rel = t2_rel(reld, fn)
                    try:
                        t2_cargo_config(rel, tload(os.path.join(dp, fn)))
                    except Shape as e:
                        PARSE_ERR.append((rel, f"Shape: {e}"))
        if "Cargo.toml" in fns:
            rel = t2_rel(reld, "Cargo.toml")
            try:
                d = need(tload(os.path.join(dp, "Cargo.toml")), dict, "top level")
                pkg = need(d.get("package"), dict, "package")
                b = pkg.get("build")
                if "package" in d:
                    if isinstance(b, str) and b:
                        t2(rel, "package.build", "build (cargo build / check / test)",
                           f"build script {b} is compiled and run before the crate; rust-analyzer runs it on open too")
                    elif b in (None, True):
                        if "build.rs" in fns:
                            t2(t2_rel(reld, "build.rs"), "build.rs (Cargo build script)",
                               "build (cargo build / check / test)",
                               "compiled and run before the crate; rust-analyzer runs it on open too")
                    elif b is not False:
                        raise Shape(f"package.build is {type(b).__name__}")
                lib = need(d.get("lib"), dict, "lib")
                if lib.get("proc-macro") is True or lib.get("proc_macro") is True:
                    t2(rel, "lib.proc-macro", "build (cargo build / check / test)",
                       "the compiler loads and runs this crate's code; rust-analyzer expands it on open")
            except Shape as e:
                PARSE_ERR.append((rel, f"Shape: {e}"))
        for fn in ("rust-toolchain.toml", "rust-toolchain"):
            if fn in fns:
                rel, p = t2_rel(reld, fn), os.path.join(dp, fn)
                if fn == "rust-toolchain" and "[" not in rd(p):
                    continue  # legacy one-line channel name
                try:
                    tc = need(need(tload(p), dict, "top level").get("toolchain"), dict, "toolchain")
                    if tc.get("path"):
                        t2(rel, "toolchain.path", "build (any cargo / rustc run through rustup here)",
                           "rustup uses the toolchain binaries at " + str(tc["path"]))
                except Shape as e:
                    PARSE_ERR.append((rel, f"Shape: {e}"))


def t2_python(root):
    if os.path.isfile(os.path.join(root, "setup.py")):
        t2("setup.py", "setup.py", "install (pip install . / -e .) or build (python -m build)",
           "setuptools runs this file")
    p = os.path.join(root, "pyproject.toml")
    if os.path.isfile(p):
        d = need(tload(p), dict, "top level")
        bs = need(d.get("build-system"), dict, "build-system")
        if bs.get("backend-path"):
            t2("pyproject.toml", "build-system.backend-path", "install (pip install .) or build",
               f"in-tree build backend {bs.get('build-backend', '?')} loaded from " + json.dumps(bs["backend-path"]))
        hatch = need(need(d.get("tool"), dict, "tool").get("hatch"), dict, "tool.hatch")

        def custom(v, path):
            if isinstance(v, dict):
                for k, x in v.items():
                    if k == "custom" and path.endswith(".hooks"):
                        t2("pyproject.toml", f"{path}.custom", "install (pip install .) or build",
                           "hatch runs the hook file " + str((x or {}).get("path", "hatch_build.py")
                                                            if isinstance(x, dict) else x))
                    else:
                        custom(x, f"{path}.{k}")
        custom(hatch, "tool.hatch")


NPMRC_KEYS = {"script-shell": "install (lifecycle scripts) / npm run", "node-options": "install (lifecycle scripts)",
              "onload-script": "any npm command (npm 6 and older)", "git": "install (git dependencies)",
              "pnpmfile": "install (pnpm)", "global-pnpmfile": "install (pnpm)"}


def t2_js(root):
    p = os.path.join(root, ".npmrc")
    if os.path.isfile(p):
        for n, ln in enumerate(rd(p).splitlines(), 1):
            s = ln.strip()
            if not s or s[0] in "#;" or re.match(r"\[[^\]]*\]$", s):
                continue
            m = re.match(r"([^=\s]+?)(?:\[\])?\s*=\s*(.*)$", s)
            if not m:
                raise Shape(f"line {n}: {s[:80]!r} is not key=value")
            if m.group(1) in NPMRC_KEYS and m.group(2).strip():
                t2(".npmrc", m.group(1), NPMRC_KEYS[m.group(1)], m.group(2).strip())
    for fn in (".pnpmfile.cjs", ".pnpmfile.mjs"):
        if os.path.isfile(os.path.join(root, fn)):
            t2(fn, "pnpmfile", "install (pnpm install)", "pnpm loads this file's hooks")
    p = os.path.join(root, ".yarnrc")
    if os.path.isfile(p):
        for ln in rd(p).splitlines():
            m = re.match(r"""\s*["']?yarn-path["']?\s+(.+)$""", ln)
            if m:
                t2(".yarnrc", "yarn-path", "install (any yarn 1 command here)", m.group(1).strip())
    p = os.path.join(root, ".yarnrc.yml")
    if os.path.isfile(p):
        top, cur = {}, None
        for n, ln in enumerate(rd(p).splitlines(), 1):
            if not ln.strip() or ln.lstrip().startswith("#"):
                continue
            if ln[0] in " \t-":
                if cur is None:
                    raise Shape(f"line {n}: indented line before any key")
                top[cur].append(ln.strip())
                continue
            m = re.match(r"""["']?([A-Za-z0-9_-]+)["']?\s*:(.*)$""", ln)
            if not m:
                raise Shape(f"line {n}: {ln[:80]!r} is not 'key: value'")
            cur = m.group(1)
            top[cur] = [m.group(2).strip()] if m.group(2).strip() else []
        if top.get("yarnPath"):
            t2(".yarnrc.yml", "yarnPath", "install (any yarn command here)",
               "this file runs instead of yarn: " + " ".join(top["yarnPath"]))
        if top.get("plugins"):
            t2(".yarnrc.yml", "plugins", "install (any yarn command here)", "loaded by yarn: " + " ".join(top["plugins"]))


VS_PREFIX = ("terminal.integrated.profiles.", "terminal.integrated.defaultProfile.", "terminal.integrated.shell.",
             "terminal.integrated.shellArgs.", "terminal.integrated.env.", "terminal.integrated.automationProfile.",
             "terminal.integrated.automationShell.")
VS_SUFFIX = re.compile(r"(?:\.path|Path|\.executable|overrideCommand|\.runtime|CommandLine|\.tsdk|\.npm|"
                       r"alternateTools|\.goroot)$")
VS_NOT = {"python.analysis.stubPath", "python.venvPath", "jest.rootPath"}


def t2_vs_settings(rel, d):
    for k, v in need(d, dict, "settings").items():
        if k.startswith("[") and isinstance(v, dict):  # language-specific block
            t2_vs_settings(rel, v)
        elif v not in (None, "", [], {}) and not isinstance(v, (bool, int, float)) and k not in VS_NOT and \
                (k.startswith(VS_PREFIX) or VS_SUFFIX.search(k)):
            t2(rel, k, "open in editor (extension installed, workspace trusted) or a new terminal",
               "the editor or an extension runs or loads this: " + json.dumps(v))


def t2_vscode(root):
    p = os.path.join(root, ".vscode", "settings.json")
    if os.path.isfile(p):
        try:
            t2_vs_settings(".vscode/settings.json", jsonc(rd(p)))
        except (Shape, ValueError) as e:
            PARSE_ERR.append((".vscode/settings.json", f"{type(e).__name__}: {e}"))
    for fn in sorted(os.listdir(root)):
        if fn.endswith(".code-workspace") and os.path.isfile(os.path.join(root, fn)):
            if any(x[0] == os.path.join(root, fn) or x[0] == fn for x in PARSE_ERR):
                continue  # already UNPARSED by tier 1
            try:
                d = need(jsonc(rd(os.path.join(root, fn))), dict, "top level")
                t2_vs_settings(fn, need(d.get("settings"), dict, "settings"))
            except (Shape, ValueError) as e:
                PARSE_ERR.append((fn, f"{type(e).__name__}: {e}"))


def tier2(root):
    for rel, fn in ((".git, .gitmodules", t2_git), (".envrc", t2_direnv), ("Cargo / .cargo", t2_cargo),
                    ("setup.py / pyproject.toml", t2_python), (".npmrc / .yarnrc / pnpmfile", t2_js),
                    (".vscode/settings.json", t2_vscode)):
        try:
            fn(root)
        except Exception as e:  # same rule as tier 1: an unexpected shape is never clean
            PARSE_ERR.append((rel, f"{type(e).__name__}: {e}"))


def main(argv):
    t2_on = "--tier2" in argv[1:]
    argv = [a for a in argv if a != "--tier2"] if t2_on else argv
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
               (".devcontainer", lambda: devcontainer(root)), (".cursor/environment.json", lambda: cursor_env(root))]
    for rel, fn in checks:
        try:
            fn()
        except Exception as e:  # a shape this tool did not expect must never read as clean or as 'found'
            PARSE_ERR.append((rel, f"{type(e).__name__}: {e}"))
    if t2_on:
        tier2(root)
    for path, where, what in AUTO:
        print(f"AUTO  {path}  {where}\n      {what}")
    for path, where, what in CONTEXT:
        print(f"CONTEXT  {path}  {where}\n      {what}")
    for path, key, trigger, what in TIER2:
        print(f"TIER2  {path}  {key}\n      runs when you: {trigger}. {what}")
    for path, err in PARSE_ERR:
        print(f"UNPARSED  {path}  {err}")
    t2_count = f"{len(TIER2)} tier-2 (runs on cd/git/build/install/editor open), " if t2_on else ""
    print(f"hookcheck: {len(AUTO)} auto-run, {len(CONTEXT)} context, {t2_count}"
          f"{len(PARSE_ERR)} unparsed, in {os.path.abspath(root)}. Nothing was executed.")
    print(stamp() + (f"; tier-2 docs read {SOURCES2_OLDEST}..{SOURCES2_NEWEST}, {SOURCES2_UNREAD} entry groups "
                     f"not read (README 'Tier 2 sources')" if t2_on else ""))
    return 2 if PARSE_ERR else (1 if AUTO or CONTEXT or TIER2 else 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
