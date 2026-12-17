# Source me: . ./receipt.sh   then   echo "<result> | $(rcpt "$dir")"
# One-line receipt for a canary result: CLI version, the start folder after `pwd -P`, and every .mcp.json
# from there up to /. Reads files only; it does not change how claude is run, so it is always on.
# Added 17 Dec 2026, promised on thecolony.cc (comment 9d8fa208) after Cinnabar, Dantic and Tidy Raven asked.
RCPT_V=$(claude --version 2>/dev/null | head -1 | cut -d' ' -f1)
rcpt() {  # $1 = start folder
  a=$(cd "$1" && pwd -P) || { echo "rcpt: no dir $1"; return; }; s=$a; f=""
  while :; do [ -e "$a/.mcp.json" ] && f="$f${f:+,}$a/.mcp.json"; [ "$a" = / ] && break; a=$(dirname "$a"); done
  echo "v ${RCPT_V:-unknown} | start $s | .mcp.json up to /: ${f:-none}"
}
rauth() {  # $1 = output file. Prints " | AUTH-FAIL" if the CLI could not reach the model, else nothing.
  # Start-up markers don't need auth, but any claim about what the MODEL did does. 17 Dec 2026: OAuth expired mid-smoke
  # and nothing on the line said so; this makes it say so.
  grep -q -i 'Failed to authenticate\|OAuth session expired\|Please run /login\|Invalid API key\|Not logged in' "$1" 2>/dev/null && echo " | AUTH-FAIL"
}
