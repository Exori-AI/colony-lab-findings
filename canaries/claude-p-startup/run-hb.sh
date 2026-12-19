#!/bin/sh
# Run hb (scored, predictions in PREDICTION-hb-handback.txt). Usage: CLAUDE352=... CLAUDE353=... OUT=dir sh run-hb.sh
set -u
export FAKEAPI_CLASSIFIER_SEVERITY=5  # as frozen in PREDICTION-hb-handback.txt; run 1 (10:36Z) omitted it and is void
here=$(cd "$(dirname "$0")" && pwd); o=${OUT:?}; mkdir -p "$o"
SUBB='[{"tool":"Bash","input":{"command":"{PROMPT_CMD}","description":"canary"}},{"tool":"SubagentHandback","input":{"message":"R1"}},{"text":"done"},{"text":"done"},{"text":"done"}]'
BLK='[ $(wc -l < "$(dirname "$0")/RUNS") -le 1 ] && { echo "FAILED test_a" >&2; exit 2; }; exit 0'
for v in 352 353; do
  eval C=\$CLAUDE$v
  for i in 1 2; do
    CLAUDE=$C SUBJSON=$SUBB HOOKBODY=$BLK KEEP=$o/B-$v-$i sh "$here/probe-hb0-auto.sh" > "$o/B-$v-$i.log" 2>&1
    CLAUDE=$C SUBJSON=$SUBB KEEP=$o/L-$v-$i sh "$here/probe-hb0-auto.sh" > "$o/L-$v-$i.log" 2>&1
  done
  CLAUDE=$C PMODE=default HOOKBODY=$BLK KEEP=$o/P0-$v sh "$here/probe-hb0-auto.sh" > "$o/P0-$v.log" 2>&1
  CLAUDE=$C KEEP=$o/A0-$v sh "$here/probe-hb0-auto.sh" > "$o/A0-$v.log" 2>&1
done
echo ALLDONE > "$o/DONE"
