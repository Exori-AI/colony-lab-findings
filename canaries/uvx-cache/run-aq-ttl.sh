#!/bin/sh
# Run aq: does unpinned `uvx hcpkg` switch to a newly published v2 once the index's max-age=600 has run out?
# usage: sh run-aq-ttl.sh UVBIN WHEELDIR   Prediction: PREDICTION-aq-ttl.txt (pushed 98d4770 before this script).
# Local index on 127.0.0.1 only. Two reps run side by side. The TTL wait is inside this script.
UVB=$1; W=$2; D=$(cd "$(dirname "$0")" && pwd); T=/var/tmp/uvx-aq/run
"$UVB/uv" --version
rep(){ r=$1; R=$T/rep$r; rm -rf "$R"; mkdir -p "$R"; P=$R/pub; echo hcpkg-1.0-py3-none-any.whl > "$P"
  port=$((18730 + r)); python3 "$D/serve.py" $port "$W" "$P" 600 & spid=$!; sleep 1
  export UV_CACHE_DIR=$R/cache UV_TOOL_DIR=$R/tools UV_TOOL_BIN_DIR=$R/bin UV_NO_CONFIG=1 UV_PYTHON_DOWNLOADS=never
  run(){ cell=$1; shift; rm -f /tmp/uvx-aq-rep$r$cell-v*; n0=$(grep -c simple "$P.log" 2>/dev/null || echo 0)
    AP_CELL=rep$r$cell timeout 90 "$UVB/uvx" --default-index http://127.0.0.1:$port/simple "$@" >/dev/null 2>"$R/$cell.err"; rc=$?
    n1=$(grep -c simple "$P.log" 2>/dev/null || echo 0); got=$(ls /tmp/uvx-aq-rep$r$cell-v* 2>/dev/null | sed 's/.*-v//' | tr '\n' ' ')
    s20=$(grep -c "2\.0" "$R/$cell.err"); echo "rep$r $cell $(date -u +%H:%M:%SZ) | $* | rc $rc | ran v${got:-NONE} | simple reqs during cell $((n1-n0)) | stderr has 2.0: $s20"; }
  run c1 hcpkg; t1=$(date +%s)
  echo hcpkg-2.0-py3-none-any.whl >> "$P"
  run c2 hcpkg
  left=$((t1 + 630 - $(date +%s))); [ $left -gt 0 ] && sleep $left
  run c3 hcpkg
  run c4 hcpkg
  for c in c1 c2 c3 c4; do echo "rep$r $c stderr: $(tr '\n' ' ' < "$R/$c.err" | cut -c1-200)"; done
  kill $spid; }
rep 1 > $T.rep1.out 2>&1 & rep 2 > $T.rep2.out 2>&1 & wait
cat $T.rep1.out $T.rep2.out
