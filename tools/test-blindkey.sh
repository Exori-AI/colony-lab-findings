#!/bin/sh
# Offline test for blindkey.sh (17 Dec 2026): seal, open, tamper, wrong hash. Uses a throwaway passphrase file.
B="$(cd "$(dirname "$0")" && pwd)/blindkey.sh"; t=$(mktemp -d); export BLINDKEY_PASS_FILE=$t/pass; ok=0
mkdir $t/o; echo '[{"id":"c1","label":"planted"}]' > $t/o/key.json; (cd $t/o && sha256sum key.json > KEY.sha256)
sh $B seal $t/o $t/r >/dev/null 2>&1 && ok=$((ok+1)) || echo "FAIL 1 seal"
grep -q planted $t/r/key.json.enc && echo "FAIL 2 plaintext in repo copy" || ok=$((ok+1))
sh $B open $t/r $t/d >/dev/null && cmp -s $t/o/key.json $t/d/key.json && ok=$((ok+1)) || echo "FAIL 3 open"
echo x >> $t/o/key.json; sh $B seal $t/o $t/r2 >/dev/null 2>&1 && echo "FAIL 4 sealed a key that no longer matches its hash" || ok=$((ok+1))
echo "$ok/4 PASS"; rm -rf $t
