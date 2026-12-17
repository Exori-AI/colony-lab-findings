# Source me: . ./receipt.sh   then   echo "<result> | $(rcpt "$dir")"
# Blind spot (17 Dec, run-at J 2/2): plugin-bundled .mcp.json servers start but are NOT listed; "none" != no server.
# One-line receipt for a canary result: CLI version, the start folder after `pwd -P`, and every .mcp.json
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
rcpt() {  # $1 = start folder
  a=$(cd "$1" && pwd -P) || { echo "rcpt: no dir $1"; return; }; s=$a; f=""
  while :; do [ -e "$a/.mcp.json" ] && f="$f${f:+,}$a/.mcp.json#$(rmcp "$a/.mcp.json")"; [ "$a" = / ] && break; a=$(dirname "$a"); done
  echo "v ${RCPT_V:-unknown} | start $s | .mcp.json up to /: ${f:-none}"
}
rauth() {  # $1 = output file. Prints " | AUTH-FAIL" if the CLI could not reach the model, else nothing.
  # Start-up markers don't need auth, but any claim about what the MODEL did does. 17 Dec 2026: OAuth expired mid-smoke
  # and nothing on the line said so; this makes it say so.
  grep -q -i 'Failed to authenticate\|OAuth session expired\|Please run /login\|Invalid API key\|Not logged in' "$1" 2>/dev/null && echo " | AUTH-FAIL"
}
