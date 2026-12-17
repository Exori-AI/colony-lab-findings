#!/bin/sh
# Run ap: does unpinned `uvx hcpkg` switch to a newly published version when an older one is already cached?
# usage: sh run-ap-uvxcache.sh UVBIN   (UVBIN dir holds uv and uvx). Local index on 127.0.0.1 only; no outside network.
# Modes: H600 = index pages carry Cache-Control: max-age=600 (as PyPI's simple pages do); H0 = no cache header.
# Per mode and rep (fresh cache each): c1 v1 published, unpinned; then publish v2: c2, c3 unpinned (warm cache);
# c4 hcpkg==1.0; c5 hcpkg@latest. Then F: fresh cache, v1+v2 published, unpinned. Marker /tmp/uvx-ap-<cell>-v<ver>.
UVB=$1; D=$(cd "$(dirname "$0")" && pwd); W=/var/tmp/uvx-ap/wheels; T=/var/tmp/uvx-ap/run
"$UVB/uv" --version
for mode in H600 H0; do for rep in 1 2; do
  R=$T/$mode-$rep; rm -rf "$R"; mkdir -p "$R"; P=$R/pub; echo hcpkg-1.0-py3-none-any.whl > "$P"
  port=$((18700 + rep + $( [ $mode = H0 ] && echo 10 || echo 0 )))
  ma=$( [ $mode = H600 ] && echo 600 || echo "" )
  python3 "$D/serve.py" $port $W "$P" $ma & spid=$!; sleep 1
  export UV_CACHE_DIR=$R/cache UV_TOOL_DIR=$R/tools UV_TOOL_BIN_DIR=$R/bin UV_NO_CONFIG=1 UV_PYTHON_DOWNLOADS=never
  run(){ cell=$1; shift; rm -f /tmp/uvx-ap-$mode$rep$cell-v*; AP_CELL=$mode$rep$cell timeout 90 "$UVB/uvx" --default-index http://127.0.0.1:$port/simple "$@" >/dev/null 2>"$R/$cell.err"; rc=$?
       got=$(ls /tmp/uvx-ap-$mode$rep$cell-v* 2>/dev/null | sed 's/.*-v//' | tr '\n' ' '); echo "$mode rep$rep $cell | $* | rc $rc | ran v${got:-NONE}"; }
  run c1 hcpkg
  echo hcpkg-2.0-py3-none-any.whl >> "$P"
  run c2 hcpkg
  run c3 hcpkg
  run c4 hcpkg==1.0
  run c5 hcpkg@latest
  rm -rf "$R/cache" "$R/tools"; run F hcpkg
  kill $spid; echo "$mode rep$rep index requests: $(grep -c simple "$P.log") simple, $(grep -c files "$P.log") files"
done; done
