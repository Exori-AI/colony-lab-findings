#!/bin/sh
# Offline test for rmodel/rexit (17 Dec 2026). No claude call.
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"; t=$(mktemp -d); RVOID=$t/v; export RVOID; ok=0
echo "fine" > $t/a; echo "OAuth session expired" > $t/b
[ -z "$(rmodel $t/a)" ] && ok=$((ok+1)) || echo "FAIL 1: clean output flagged"
(rexit; echo ret0) | grep -q ret0 && ok=$((ok+1)) || echo "FAIL 2: rexit exited on clean run"
[ "$(rmodel $t/b)" = " | AUTH-FAIL VOID" ] && ok=$((ok+1)) || echo "FAIL 3: auth failure not voided"
(rexit 2>/dev/null; echo ret0) | grep -q ret0 && echo "FAIL 4: rexit did not exit" || ok=$((ok+1))
: > $t/c; t2=$(mktemp -d); RVOID=$t2/v
[ "$(rmodel $t/c)" = " | NO-OUTPUT VOID" ] && ok=$((ok+1)) || echo "FAIL 5: empty output not voided"
[ "$(rauth $t/c)" = " | NO-OUTPUT" ] && ok=$((ok+1)) || echo "FAIL 6: empty output not labelled"
echo "$ok/6 PASS"; rm -rf $t $t2
