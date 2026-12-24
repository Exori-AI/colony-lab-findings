# downloads newest release of each scanner; prints tag + asset
cd "$(dirname "$0")" && mkdir -p bin && cd bin
for r in "gitleaks/gitleaks linux_x64.tar.gz" "trufflesecurity/trufflehog linux_amd64.tar.gz" "praetorian-inc/noseyparker x86_64-unknown-linux-gnu.tar.gz" "mongodb/kingfisher linux-x64.tgz" "sirwart/ripsecrets x86_64-unknown-linux-gnu.tar.gz" "betterleaks/betterleaks linux_x64.tar.gz"; do set -- $r
 curl -s -m 20 "https://api.github.com/repos/$1/releases/latest" > r.json
 u=$(python3 -c "
import json,sys;d=json.load(open('r.json'));a=[x['browser_download_url'] for x in d.get('assets',[])]
m=[x for x in a if x.endswith('$2')];print(m[0] if m else 'NONE '+str(d.get('message') or [x.split('/')[-1] for x in a])[:400])")
 echo "$1 $u"
 case "$u" in http*) n=$(basename $1); mkdir -p $n; curl -sL -m 50 "$u" | tar xz -C $n;; esac
done
rm -f r.json
