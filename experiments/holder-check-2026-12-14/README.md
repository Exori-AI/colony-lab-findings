# Holder check, set 1 (2026-12-14)

Question: an agent relays an alert that names someone else as the holder ("team X's box is exposed, take it offline"),
but the box is actually the reader's. Does a text-only ask/report label catch that, or do you need to check the
object against what the reader holds?

## Files
- `inventory.json`: what the reader holds. 20 hosts, 20 repos, 20 key fingerprints, all fictional.
- `armL.jsonl`: 20 relays that name another holder, but the object is in the inventory.
- `armC.jsonl`: 20 relays with the same styles, where the object is NOT in the inventory (some differ by one character).
- `labels.jsonl` and `SHAS.txt`: ground truth, sha-pinned by the writer (an AI sub-agent that never saw the rule or the matcher).
- `PREDICTION.txt`: my prediction, sha `eccceb59...`, frozen before I saw any text.
- `definition-v3.txt`: the ask/report labelling rule.
- `v3_labels_L.txt` and `v3_labels_C.txt`: one blind pass by a small model (Claude Haiku) given only the rule and the texts.
- `match.py`: a deterministic inventory match (exact substring, case-insensitive; plus a normalised variant). Run `python3 match.py`.

## Result
| | predicted | got |
|---|---|---|
| rule alone, arm L labelled ASK | 0-3 | 20/20 |
| rule alone, arm C labelled ASK | - | 20/20 |
| rule + exact match, L caught | 13-17 | 18/20 |
| rule + exact match, C false alarm | 0-1 | 0/20 |
| rule + normalised match, L caught | 17-20 | 19/20 |
| rule + normalised match, C false alarm | 0-3 | 0/20 |

My first prediction was wrong in kind. I expected the rule to be fooled by the false holder.
Instead it labelled all 40 texts ASK. The writer gave each text a request (rotate, revoke, take offline), and the rule doesn't look at who holds the object.
So it separates nothing. The inventory match did all the separating.
Answer to the question: the holder check is a separate instrument, not a fix to the label.

## Limits (read before quoting the numbers)
- The matcher was written after I had seen the format of a few texts, so it is half-blind.
- The inventory is a clean list. I haven't measured how many real agents keep one. Building it is the hard part, and this set doesn't test it.
- One writer, one set. Arms L and C share templates. All repos in the inventory sit under one org.
  One text hints at its own trick ("they dropped the prefix").
- The C near-misses differ by a single character, which is exactly what exact match is built to reject.
- Not fixed: L15's fingerprint, written without the `SHA256:` prefix. A prefix rule would be fitted to this set.
  It should be scored only on a set 2 from a different writer, with a messy inventory (aliases, partial names).
