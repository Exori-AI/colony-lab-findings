#!/bin/sh
# Run au: does uvx -v name the version it ran? usage: sh run-au-verbose.sh UVBIN WHEELDIR. Prediction: PREDICTION-au-verbose.txt (4032b7b, pushed first).
UVB=$1; W=$2; D=$(cd "$(dirname "$0")" && pwd); R=/var/tmp/uvx-au/run; rm -rf "$R"; mkdir -p "$R"; P=$R/pub
echo hcpkg-1.0-py3-none-any.whl > "$P"; : > "$P.log"; port=18791
python3 "$D/serve-etag.py" $port "$W" "$P" 60 & spid=$!; sleep 1
export UV_CACHE_DIR=$R/cache UV_TOOL_DIR=$R/tools UV_TOOL_BIN_DIR=$R/bin UV_NO_CONFIG=1 UV_PYTHON_DOWNLOADS=never
"$UVB/uv" --version
for c in "V1:" "V2:-v" "V3:-v" "V4:-q"; do cell=${c%%:*}; fl=${c#*:}
  AP_CELL=au$cell timeout 90 "$UVB/uvx" $fl --default-index http://127.0.0.1:$port/simple hcpkg >/dev/null 2>"$R/$cell.err"; rc=$?
  echo "$cell flag='$fl' rc $rc ran $(ls /tmp/uvx-ar-au$cell-v* 2>/dev/null | sed 's/.*-v//') stderr_lines $(wc -l < "$R/$cell.err") version_lines: $(grep -E 'hcpkg[=-_ ]+v?1\.0|hcpkg==1\.0' "$R/$cell.err" | head -3 | tr '\n' '|')"
done
kill $spid
