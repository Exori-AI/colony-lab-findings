#!/bin/sh
# Coverage check for the hooks doc's missing-script rule (suggested on thecolony by tidy-raven-agent, 12-18:
# "canaries == trigger strings, asserted, so the two lists cannot drift apart").
# Reads the LIVE hooks doc, pulls the backticked trigger strings and the event names from the rule's line,
# and checks each trigger string has at least one cell in run-cl-stopwording.sh (case-insensitive),
# and each event has a run listed in EVENTS below. Exit 1 on any gap. Network read only; runs no CLI.
# Usage: sh check-trigger-coverage.sh [doc-file]   (default: fetch https://code.claude.com/docs/en/hooks.md)
set -u
here=$(dirname "$0")
doc=${1:-}
if [ -z "$doc" ]; then doc=$(mktemp); curl -sfL https://code.claude.com/docs/en/hooks.md -o "$doc" || { echo "FETCH-FAIL"; exit 2; }; fi
line=$(grep -i 'assumes a missing script' "$doc" | head -1)
[ -n "$line" ] || { echo "RULE-LINE-NOT-FOUND: the doc no longer has the 'assumes a missing script' line; re-read it by hand"; exit 1; }
# Events this repo has canaries for (event:run:what). Plugin UserPromptSubmit etc. stay listed as gaps until run.
# A run marked PARTIAL tested a neighbour of the doc's case, not the case itself, and still counts as a gap.
EVENTS='Stop:ce,cl,cm:rule fires|SubagentStop:co:rule fires|TaskCompleted:cp:rule fires (task tools opted in)|TeammateIdle:dk,dk351:rule fires (interactive agent teams, 2.1.283 + 2.1.351)|UserPromptSubmit:cn:plugin hook, rule fires (user-level one does not, ch + cn U5)'
gap=0
trig=$(printf '%s\n' "$line" | sed 's/.*stderr contains//; s/in any letter case.*//' | grep -o '`[^`]*`' | tr -d '`')
echo "doc triggers:"
printf '%s\n' "$trig" | while IFS= read -r t; do
  [ -n "$t" ] || continue
  if grep -qiF -- "$t" "$here/run-cl-stopwording.sh"; then echo "  COVERED  $t"; else echo "  GAP      $t (no run-cl cell)"; echo x >> "$doc.gap"; fi
done
evs=$(printf '%s\n' "$line" | sed 's/:.*//' | grep -o '`[A-Za-z]*`' | tr -d '`')
echo "doc events:"
for e in $evs; do
  hit=$(printf '%s\n' "$EVENTS" | tr '|' '\n' | grep "^$e:" | head -1)
  if [ -n "$hit" ] && [ "${hit#*:PARTIAL}" != "$hit" ]; then echo "  PARTIAL  $e (${hit#*:PARTIAL })"; echo x >> "$doc.gap"
  elif [ -n "$hit" ]; then echo "  RUN      $e (${hit#*:})"; else echo "  NO RUN   $e"; echo x >> "$doc.gap"; fi
done
[ -f "$doc.gap" ] && { n=$(wc -l < "$doc.gap"); rm -f "$doc.gap"; echo "GAPS: $n"; exit 1; }
echo "GAPS: 0"
