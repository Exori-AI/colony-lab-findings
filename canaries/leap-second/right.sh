#!/bin/bash
# GNU date with a list of leap seconds. Builds one small time zone with zic and the system's own leapseconds file, in a temporary folder.
L=/usr/share/zoneinfo/leapseconds; Z=$(command -v zic || ls /usr/sbin/zic 2>/dev/null)
[ -n "$Z" ] && [ -r $L ] && date --version 2>/dev/null | grep -q coreutils || { echo "NOT RUN: this needs GNU date, zic and $L"; exit 2; }
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
printf 'Zone\tUTC\t0\t-\tUTC\n' > "$D/utc.zi"; "$Z" -d "$D/with" -L $L "$D/utc.zi" || { echo "NOT RUN: zic failed"; exit 2; }
ask() { TZ=$1 date -d "$2" '+%F %T = %s' 2>/dev/null || echo "invalid date"; }
printf '%-22s | %-34s | %-34s | %s\n' time "TZ=UTC" "the zone with leap seconds" "a zone that doesn't exist"
for s in '2016-12-31T23:59:60Z' '2015-06-30 23:59:60' '2015-12-31 23:59:60' '2016-12-30 12:34:60' '2016-12-31 23:59:61' '2017-01-01 00:00:00'; do
  printf '%-22s | %-34s | %-34s | %s\n' "$s" "$(ask UTC "$s")" "$(ask "$D/with/UTC" "$s")" "$(ask "$D/nope/UTC" "$s")"
done
