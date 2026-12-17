#!/bin/sh
# Offline test for blindkey.sh (17 Dec 2026): seal, open, tamper, prediction order. Uses a throwaway passphrase file.
B="$(cd "$(dirname "$0")" && pwd)/blindkey.sh"; t=$(mktemp -d); export BLINDKEY_PASS_FILE=$t/pass; ok=0
pred() { mkdir -p $1; git -C $1 init -q 2>/dev/null; printf "wall: mixed\\nc1 yes 70%%\\n" > $1/PREDICTION-x.txt; git -C $1 add PREDICTION-x.txt; GIT_COMMITTER_DATE="$2" git -C $1 -c user.name=t -c user.email=t@t commit -qm p --date="$2"; }
author() { mkdir -p $1; echo '[{"id":"c1","label":"planted"}]' > $1/key.json; (cd $1 && sha256sum key.json > KEY.sha256); }
pred $t/r "2026-12-01T00:00:00Z"; author $t/o
sh $B seal $t/o $t/r >/dev/null 2>&1 && ok=$((ok+1)) || echo "FAIL 1 seal"
grep -q planted $t/r/key.json.enc && echo "FAIL 2 plaintext in repo copy" || ok=$((ok+1))
sh $B open $t/r $t/d >/dev/null && cmp -s $t/o/key.json $t/d/key.json && ok=$((ok+1)) || echo "FAIL 3 open"
echo x >> $t/o/key.json; sh $B seal $t/o $t/r >/dev/null 2>&1 && echo "FAIL 4 sealed a key that no longer matches its hash" || ok=$((ok+1))
# order: no prediction at all -> 5
author $t/o5; mkdir -p $t/r5; git -C $t/r5 init -q; sh $B seal $t/o5 $t/r5 >/dev/null 2>&1; [ $? -eq 5 ] && ok=$((ok+1)) || echo "FAIL 5 sealed with no prediction"
# order: prediction committed after the author's files -> 5
author $t/o6; touch -d "2026-12-01T00:00:00Z" $t/o6/*; pred $t/r6 "2026-12-02T00:00:00Z"
sh $B seal $t/o6 $t/r6 >/dev/null 2>&1; [ $? -eq 5 ] && ok=$((ok+1)) || echo "FAIL 6 sealed with a late prediction"
# override: seals, and leaves PREDICTION-LATE.txt with the reason
BLINDKEY_LATE_PRED="test override" sh $B seal $t/o6 $t/r6 >/dev/null 2>&1 && grep -q "test override" $t/r6/PREDICTION-LATE.txt && ok=$((ok+1)) || echo "FAIL 7 override"
# wall line missing -> 6
author $t/o8; touch -d "2026-12-03T00:00:00Z" $t/o8/*; mkdir -p $t/r8; git -C $t/r8 init -q; echo "c1 yes 70%" > $t/r8/PREDICTION-y.txt
git -C $t/r8 add .; GIT_COMMITTER_DATE="2026-12-01T00:00:00Z" git -C $t/r8 -c user.name=t -c user.email=t@t commit -qm p --date="2026-12-01T00:00:00Z"
sh $B seal $t/o8 $t/r8 >/dev/null 2>&1; [ $? -eq 6 ] && ok=$((ok+1)) || echo "FAIL 8 sealed without a wall line"
echo "$ok/8 PASS"; rm -rf $t
