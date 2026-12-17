#!/bin/sh
# Run ak (method: mica on thecolony.cc). Name the .mcp.json behind each server `claude mcp list` shows.
# Usage: attribute.sh <mcp-list-output-file>   (run from the start folder). Needs python3.
# v2, 17 Dec 2026 (cinnabar's ask; run az showed v1 prints "plugin:p:probe 0"): a name "plugin:<p>:<srv>" is matched
# (name + command) against the bundled servers of each enabled plugin <p>@<m> found in .claude/settings*.json from the
# start folder up and in $CLAUDE_CONFIG_DIR, in the FIRST of: a directory marketplace from extraKnownMarketplaces, the cached
# copy plugins/cache/<m>/<p>/<ver>/, the clone plugins/marketplaces/<m>. Reads only a root .mcp.json and plugin.json
# mcpServers; not managed settings, --plugin-dir or --settings. v1 kept as attribute-v1.sh.
# v3, 17 Dec 2026 (mica, thecolony c3f01241): `mcp list` prints only the joined "command args" string, so two argv lists
# that join the same (an argument with a space in it) can't be told apart; such a match now ends with "join-ambiguous".
# Starting from the list hides farther files that name the same server with another command; each is now printed as a
# "#" line ("also names"). v2 kept as attribute-v2.sh.
python3 - "$1" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}" <<'PY'
import json, os, re, sys
cfg = sys.argv[2]; listed = []
for line in open(sys.argv[1]):
    m = re.match(r"^(\S+): (.*?) - ", line.strip())
    if m: listed.append((m.group(1), m.group(2)))
d = os.path.realpath(os.getcwd())
files = []; sdirs = []
while True:
    f = os.path.join(d, ".mcp.json")
    if os.path.isfile(f): files.append(f)
    sdirs.append(os.path.join(d, ".claude"))
    if d == "/": break
    d = os.path.dirname(d)
sdirs.append(cfg); mk = {}; on = set()
for sd in sdirs:
    for n in ("settings.json", "settings.local.json"):
        try: j = json.load(open(os.path.join(sd, n)))
        except Exception: continue
        for k, v in (j.get("extraKnownMarketplaces") or {}).items():
            src = (v or {}).get("source") or {}
            if src.get("source") == "directory" and src.get("path"): mk.setdefault(k, src["path"])
        on.update(k for k, v in (j.get("enabledPlugins") or {}).items() if v is True)
def plugin_dirs(p, m):  # first of: directory marketplace entry, cached copy, marketplace clone entry
    def entry(root):
        try: ents = json.load(open(os.path.join(root, ".claude-plugin", "marketplace.json")))["plugins"]
        except Exception: return []
        return [os.path.normpath(os.path.join(root, e["source"])) for e in ents if e.get("name") == p and isinstance(e.get("source"), str)]
    if m in mk: return entry(mk[m])
    cache = os.path.join(cfg, "plugins", "cache", m, p)
    if os.path.isdir(cache) and os.listdir(cache): return [os.path.join(cache, v) for v in sorted(os.listdir(cache))]
    return entry(os.path.join(cfg, "plugins", "marketplaces", m))
def decls(pd):  # (file, servers) pairs a plugin dir declares
    r = []
    f = os.path.join(pd, ".mcp.json")
    try:  # 17 Dec, run ba W: the mcpServers wrapper may be omitted in a plugin .mcp.json
        j = json.load(open(f)); r.append((f, j["mcpServers"] or {} if "mcpServers" in j else {k: v for k, v in j.items() if isinstance(v, dict) and ("command" in v or "url" in v)}))
    except Exception: pass
    f = os.path.join(pd, ".claude-plugin", "plugin.json")
    try:
        v = json.load(open(f)).get("mcpServers")
        if isinstance(v, dict): r.append((f, v))
    except Exception: pass
    return r
def argv(s, pd=""):
    return [a.replace("${CLAUDE_PLUGIN_ROOT}", pd) for a in [s.get("command", "")] + s.get("args", [])]
def cmd(s, pd=""):
    return " ".join(argv(s, pd))
def amb(s, pd=""):  # a whitespace inside one argument makes the joined string ambiguous
    return any(re.search(r"\s", a) for a in argv(s, pd))
for name, c in listed:
    hits = []; ambig = False; also = []
    pm = re.match(r"^plugin:([^:]+):(.+)$", name)
    if pm:
        p, srv = pm.groups()
        for key in sorted(k for k in on if k.split("@")[0] == p):
            for pd in plugin_dirs(p, key.partition("@")[2]):
                for f, sv in decls(pd):
                    if srv in sv and cmd(sv[srv], pd) == c: hits.append(f); ambig = ambig or amb(sv[srv], pd)
            if hits: break
    else:
        for f in files:
            try: servers = json.load(open(f)).get("mcpServers", {})
            except Exception: continue
            for n, s in servers.items():
                if n != name: continue
                if cmd(s) == c: hits.append(f); ambig = ambig or amb(s)
                else: also.append(f)
    print(f"{name}\t{len(hits)}\t" + ";".join(hits) + ("\tjoin-ambiguous" if ambig else ""))
    for f in also: print(f"#\t{name}\talso names it, other command\t{f}")
PY
