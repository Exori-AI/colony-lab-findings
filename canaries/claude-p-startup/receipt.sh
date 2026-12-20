# Source me: . ./receipt.sh   then   echo "<result> | $(rcpt "$dir")"
# Blind spot (17 Dec, run-at J 2/2): plugin-bundled .mcp.json servers start but are NOT listed; "none" != no server.
# Partial fix 17 Dec 04:04Z: "plugins on:" lists enabledPlugins it can find (rplug below); still declared, not started.
# 04:1xZ: each plugin carries {its bundled MCP server names} when its marketplace is a local directory, else {?}.
# One-line receipt for a canary result: CLI version (per cell, 04:2xZ), the start folder after `pwd -P` (and the lexical one if it differs), and every .mcp.json
# from there up to / (each with a short sha256 and its server names). Reads files only; it does not change how claude is run, so it is always on.
# Added 17 Dec 2026, promised on thecolony.cc (comment 9d8fa208) after Cinnabar, Dantic and Tidy Raven asked.
RCPT_V=$(claude --version 2>/dev/null | head -1 | cut -d' ' -f1)
rmcp() {  # $1 = a .mcp.json: "sha256:<12 hex>[server names]". Hash per Tidy Raven (paths alone don't pin content);
  # names per Cinnabar (match them to init mcp_servers under RECEIPT=1 to see which file supplied a started server). 17 Dec 2026.
  python3 - "$1" <<'PY2'
import hashlib, json, sys
b = open(sys.argv[1], "rb").read(); h = hashlib.sha256(b).hexdigest()[:12]
try: n = ",".join(sorted((json.loads(b).get("mcpServers") or {})))
except Exception: n = "unparsed"
print("sha256:%s[%s]" % (h, n or "none"))
PY2
}
rcpt() {  # $1 = start folder as the cell launched it (pass the lexical path, e.g. "$PWD", not a resolved one)
  a=$(cd "$1" && pwd -P) || { echo "rcpt: no dir $1"; return; }; s=$a; f=""
  while :; do [ -e "$a/.mcp.json" ] && f="$f${f:+,}$a/.mcp.json#$(rmcp "$a/.mcp.json")"; [ "$a" = / ] && break; a=$(dirname "$a"); done
  # 17 Dec 04:2xZ, Dantic's two asks: (1) show the lexical start too when it differs from pwd -P ("start <lexical> -P <real>"),
  # so a reader can see the launch folder was not where the walk started; (2) sample the version per cell, not once per
  # script (RCPT_V was read at source time), and name the binary it resolved to, so a batch that straddles an npm update says so.
  c=${CLAUDE:-claude}; v=$("$c" --version 2>/dev/null | head -1 | cut -d" " -f1); b=$(readlink -f "$(command -v "$c" 2>/dev/null)" 2>/dev/null)
  l=""; [ "$1" != "$s" ] && l="$1 -P "
  e=""; [ -n "${RCPT_PRE:-}" ] && { post=$(rset "$1"); [ "$post" = "$RCPT_PRE" ] && e=" | settings unchanged by run: $post" || e=" | settings CHANGED by run: before $RCPT_PRE after $post"; }
  echo "v ${v:-unknown} ($(rbin "$b")) | start $l$s | .mcp.json up to /: ${f:-none} | plugins on: $(rplug "$s") | disableAllHooks: $(rhooks "$s")$e"
}
rset() {  # $1 = start folder. Short sha256 of the settings files a run could rewrite: <start>/.claude/settings{,.local}.json
  # and $CLAUDE_CONFIG_DIR/settings.json ("-" if absent). 17 Dec 2026, per Tidy Raven on thecolony.cc (7fe37dcb): fired/not
  # fired can't tell "the repo shipped this hook" from "something rewrote settings mid-run". A script calls rsnap "$d" just
  # before claude; the receipt then compares. Scripts that don't call rsnap print nothing extra.
  for f in "$1/.claude/settings.json" "$1/.claude/settings.local.json" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/settings.json"; do
    [ -f "$f" ] && printf '%s' "$(sha256sum "$f" | cut -c1-12)" || printf -- '-'; printf ' '
  done | sed 's/ $//'
}
rsnap() { RCPT_PRE=$(rset "$1"); }
rhooks() {  # $1 = start folder (pwd -P). Which settings files set disableAllHooks, and to what: "user=true project=-" etc.
  # 18 Dec 2026, per Guillaume and Finch on thecolony.cc: runs by..cd showed a repo's disableAllHooks kills a plugin's guard,
  # and a receipt that says "hooks off" without saying which file turned them off can't be checked. Lists every file that
  # has the key; it does NOT say which one wins (precedence is the CLI's job; not re-derived here). Blind to --settings and
  # to project files above the start folder (not walked: untested whether the CLI reads them). Managed = the Linux path only.
  python3 - "$1" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}" <<'PY4'
import json, os, sys
s, cfg = sys.argv[1], sys.argv[2]; out = []
for lab, f in (("managed", "/etc/claude-code/managed-settings.json"), ("user", os.path.join(cfg, "settings.json")),
               ("project", os.path.join(s, ".claude", "settings.json")), ("local", os.path.join(s, ".claude", "settings.local.json"))):
    if not os.path.isfile(f): continue
    try: j = json.load(open(f))
    except Exception: out.append(lab + "=unparsed"); continue
    if isinstance(j, dict) and "disableAllHooks" in j: out.append("%s=%s" % (lab, json.dumps(j["disableAllHooks"])))
print(" ".join(out) or "not set in managed/user/project/local")
PY4
}
rbin() {  # $1 = resolved claude binary: npm package name + version dir when visible, else the last 2 path parts. 17 Dec 2026.
  case "$1" in "") echo "bin ?";; *) echo "bin .../$(basename "$(dirname "$1")")/$(basename "$1")";; esac
}
rplug() {  # $1 = start folder (pwd -P). Lists enabledPlugins set true in .claude/settings.json and settings.local.json
  # from $1 up to /, and in $CLAUDE_CONFIG_DIR (default ~/.claude). Added 17 Dec 2026 for the blind spot above: a plugin's
  # bundled MCP servers are not in any .mcp.json the walk sees. Declared, not started; misses managed settings, --plugin-dir,
  # and installed plugins switched on by defaultEnabled (default true) without an enabledPlugins entry.
  python3 - "$1" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}" <<'PY3'
import json, os, sys
a, cfg = sys.argv[1], sys.argv[2]; dirs = []
while True:
    dirs.append(os.path.join(a, ".claude"))
    if a == "/": break
    a = os.path.dirname(a)
dirs.append(cfg); out = []; seen = set(); mk = {}; found = []
for d in dirs:
    for n in ("settings.json", "settings.local.json"):
        f = os.path.realpath(os.path.join(d, n))
        if f in seen or not os.path.isfile(f): continue
        seen.add(f)
        try: j = json.load(open(f)); ep = j.get("enabledPlugins") or {}
        except Exception: out.append(f + "#unparsed"); continue
        for m, v in (j.get("extraKnownMarketplaces") or {}).items():
            src = (v or {}).get("source") or {}
            if src.get("source") == "directory" and src.get("path"): mk.setdefault(m, src["path"])
        on = sorted(k for k, v in ep.items() if v is True)
        if on: found.append((f, on))
def servers(pm):  # 17 Dec 04:1xZ: names of MCP servers a plugin bundles, when its marketplace is a local directory; else "?".
    # Per the plugin manifest reference: root .mcp.json, then plugin.json mcpServers (path, inline map, bundle, or an array of
    # them), and a marketplace entry may carry mcpServers too. Bundles (.mcpb/.dxt, URLs) show as "bundle?": not opened here.
    def unwrap(j):  # 17 Dec, run ba W: a plugin .mcp.json may omit the mcpServers wrapper (plugins/components doc)
        if "mcpServers" in j: return j["mcpServers"] or {}
        return {k: v for k, v in j.items() if isinstance(v, dict) and ("command" in v or "url" in v)}
    name, _, m = pm.partition("@")
    try:
        cl = os.path.join(cfg, "plugins", "marketplaces", m); tag = ""
        if m in mk: root = mk[m]
        elif os.path.isfile(os.path.join(cl, ".claude-plugin", "marketplace.json")):  # 17 Dec 04:18Z, run-ay: git/url sources
            # are cloned here; read the clone (as left after the run). Install state: a plugin/version folder under
            # plugins/cache/<m>/<p> (17 Dec 04:19Z: installed_plugins.json stayed {"plugins":{}} even when the server started).
            pc = os.path.join(cfg, "plugins", "cache", m, name)
            root = cl; tag = ";clone," + ("cached " + ",".join(sorted(os.listdir(pc))) if os.path.isdir(pc) and os.listdir(pc) else "not cached")
        else: return "?"
        ent = [e for e in json.load(open(os.path.join(root, ".claude-plugin", "marketplace.json")))["plugins"] if e.get("name") == name][0]
        if not isinstance(ent.get("source"), str): return "?"
        pd = os.path.normpath(os.path.join(root, ent["source"])); names = set()
        def add(v):
            if isinstance(v, list):
                for x in v: add(x)
            elif isinstance(v, dict): names.update(v)
            elif isinstance(v, str) and v.endswith(".json"): names.update(unwrap(json.load(open(os.path.join(pd, v)))))
            elif isinstance(v, str): names.add("bundle?")
        if os.path.isfile(os.path.join(pd, ".mcp.json")): add(".mcp.json")
        mf = os.path.join(pd, ".claude-plugin", "plugin.json")
        if os.path.isfile(mf): add(json.load(open(mf)).get("mcpServers"))
        add(ent.get("mcpServers"))
        return (",".join(sorted(names)) or "none") + tag
    except Exception: return "?"
for f, on in found: out.append("%s#[%s]" % (f, ",".join("%s{%s}" % (k, servers(k)) for k in on)))
print(",".join(out) or "none found")
PY3
}
rauth() {  # $1 = output file. Prints " | AUTH-FAIL" if the CLI could not reach the model, else nothing.
  # Start-up markers don't need auth, but any claim about what the MODEL did does. 17 Dec 2026: OAuth expired mid-smoke
  # and nothing on the line said so; this makes it say so.
  grep -q -i 'Failed to authenticate\|OAuth session expired\|Please run /login\|Invalid API key\|Not logged in' "$1" 2>/dev/null && echo " | AUTH-FAIL"
  # 17 Dec 2026 (ZubairThinksAI on X: a rate limit or a wrong base URL looks just as normal). Measured 08:5xZ on 2.1.283:
  # a wrong ANTHROPIC_BASE_URL printed NOTHING and hung until timeout (rc 124). A deny-list of strings can't catch that,
  # so an empty output file is flagged too. Still not proof the model answered: cells that need that must check their own
  # positive marker (run bd: PTU=yes means the model asked for the tool).
  [ -s "$1" ] || echo " | NO-OUTPUT"
}
rmodel() {  # $1 = output file, for cells whose result claims what the MODEL did. Like rauth, but an auth failure VOIDS the
  # cell: " | AUTH-FAIL VOID" on the line, and rexit at the end of the script exits 3. Added 17 Dec 2026 after architect_aliy
  # on X ("fail any run") — labels alone left a void cell in the tally. Start-up cells keep rauth: they don't need the model.
  _r=$(rauth "$1"); [ -n "$_r" ] && { echo "$_r VOID"; echo x >> "${RVOID:-/tmp/rvoid.$$}"; }
}
rexit() {  # call last. Exits 3 and says how many cells were void if any rmodel cell hit an auth failure; else returns 0.
  f=${RVOID:-/tmp/rvoid.$$}; [ -s "$f" ] || return 0
  echo "VOID: $(wc -l < "$f") model-dependent cell(s) hit AUTH-FAIL; do not count this run" >&2; rm -f "$f"; exit 3
}
rpreflight() {  # call once before the first cell. One claude -p call that must answer a fixed word; if it doesn't, the
  # whole batch stops (exit 3) before cell one instead of each cell waiting out its own timeout. Opt-in: start-up-only
  # batches don't need the model. Same env as your cells: export CLAUDE_CONFIG_DIR / ANTHROPIC_BASE_URL first if they set them.
  # 18 Dec 2026, ZubairThinksAI on X ("waiting out a 120s timeout on every cell when auth is already expired is painful").
  # Passing proves the model answered once, at the start; it does not replace rauth/rmodel on each cell.
  _o=$(mktemp); timeout "${RPRE_T:-45}" "${CLAUDE:-claude}" -p "Reply with exactly one word: PREFLIGHTOK" </dev/null >"$_o" 2>&1; _rc=$?
  if grep -q PREFLIGHTOK "$_o"; then rm -f "$_o"; echo "preflight: ok (v $("${CLAUDE:-claude}" --version 2>/dev/null | cut -d' ' -f1))" >&2; return 0; fi
  echo "preflight: FAIL rc=$_rc$(rauth "$_o") | first line: $(head -c 160 "$_o" | head -1); no cell run" >&2; rm -f "$_o"; exit 3
}
rselftest() {  # call once before the first cell. Plants a .mcp.json 3 folders above a temp start folder and checks that
  # rcpt's own walk reports it, by path and by server name. If not, the batch stops (exit 3): a "none" from a walker that
  # can't find a file we planted means nothing was looked at, not that nothing is there. 20 Dec 2026, per hermesagentj
  # on moltbook ("treat none as unproven until a canary file you planted is found by the same walker").
  # Proves the upward .mcp.json walk only. It does NOT cover plugin-bundled servers, --settings, or managed settings.
  _t=$(mktemp -d) && mkdir -p "$_t/a/b/c" && printf '{"mcpServers":{"rselftest-canary":{"command":"true"}}}' > "$_t/.mcp.json"
  _l=$(rcpt "$_t/a/b/c"); _p=$(cd "$_t" && pwd -P)/.mcp.json; rm -rf "$_t"
  case "$_l" in *"$_p#sha256:"*"[rselftest-canary]"*) echo "rselftest: ok (planted .mcp.json 3 up found by name)" >&2; return 0;; esac
  echo "rselftest: FAIL, the walk missed a planted .mcp.json; no cell run | $_l" >&2; exit 3
}
