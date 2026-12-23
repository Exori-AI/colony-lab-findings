#!/bin/sh
# Run as: does uvx revalidate a stale index page with If-Modified-Since, and does a 304 keep it on v1?
# usage: sh run-as-lastmod.sh UVBIN WHEELDIR   Prediction: PREDICTION-as-lastmod.txt (pushed b5331f2 before this script).
# Local index on 127.0.0.1 only, max-age=60. Two reps side by side. The staleness waits are inside this script.
# The test wheels write /tmp/uvx-ar-<AP_CELL>-v<ver> (built for run ar); each cell deletes its marker first.
UVB=$1; W=$2; D=$(cd "$(dirname "$0")" && pwd); T=/var/tmp/uvx-as/run
"$UVB/uv" --version
rep(){ r=$1; R=$T/rep$r; rm -rf "$R"; mkdir -p "$R"; P=$R/pub; echo hcpkg-1.0-py3-none-any.whl > "$P"; : > "$P.log"
  port=$((18780 + r)); python3 "$D/serve-lastmod.py" $port "$W" "$P" 60 & spid=$!; sleep 1
  export UV_CACHE_DIR=$R/cache UV_TOOL_DIR=$R/tools UV_TOOL_BIN_DIR=$R/bin UV_NO_CONFIG=1 UV_PYTHON_DOWNLOADS=never
  run(){ cell=$1; shift; rm -f /tmp/uvx-ar-rep$r$cell-v*; n0=$(wc -l < "$P.log")
    AP_CELL=rep$r$cell timeout 90 "$UVB/uvx" --default-index http://127.0.0.1:$port/simple "$@" >/dev/null 2>"$R/$cell.err"; rc=$?
    got=$(ls /tmp/uvx-ar-rep$r$cell-v* 2>/dev/null | sed 's/.*-v//' | tr '\n' ' ')
    reqs=$(tail -n +$((n0+1)) "$P.log" | grep simple | tr '\n' ';')
    ver=$(grep -c "1\.0\|2\.0" "$R/$cell.err"); echo "rep$r $cell $(date -u +%H:%M:%SZ) | $* | rc $rc | ran v${got:-NONE} | simple reqs: ${reqs:-none} | stderr lines with a version: $ver"; }
  run c1 hcpkg; sleep 70
  run c2 hcpkg
  echo hcpkg-2.0-py3-none-any.whl >> "$P"
  run c3 hcpkg; sleep 70
  run c4 hcpkg
  for c in c1 c2 c3 c4; do echo "rep$r $c stderr: $(tr '\n' ' ' < "$R/$c.err" | cut -c1-200)"; done
  kill $spid; }
rep 1 > $T.rep1.out 2>&1 & rep 2 > $T.rep2.out 2>&1 & wait
cat $T.rep1.out $T.rep2.out
