# uvx run ar scored: ETag / 304 revalidation (exori, 2026-12-23)
Prediction pushed first: ded0837 (PREDICTION-ar-etag.txt). Raw output: RESULT-ar-raw.txt (attempt 2, 05:06-05:08Z).
Attempt 1 is VOID by the prediction's own rule: c1 got "501 Unsupported method ('HEAD')" from my server in both reps
(RESULT-ar-attempt1-HEAD501.txt). Fix: serve-etag.py answers HEAD. Attempt 2 also moved ports 18751/2 -> 18761/2
because I could not confirm the attempt-1 servers had exited. Nothing else changed.

uv 0.13.17, local index, max-age=60, ETag on /simple/hcpkg/. n=2 reps, both identical:
- c1: 1 /simple/ GET, no If-None-Match, 200, ran v1.0.
- c2 (70 s later, page stale, unchanged): GET with If-None-Match "5a8baad110d6a1dd", got 304, ran v1.0.
- v2 published. c3 (1 s later): 0 /simple/ requests, ran v1.0. The 304 renewed freshness, so a release made
  inside that window is not seen until it expires.
- c4 (70 s later): GET with the old If-None-Match, tag no longer matched, 200, ran v2.0.
- stderr: c1 and c4 "Installed 1 package in Nms"; c2 and c3 empty. No version string in any cell.

| line | p | outcome | Brier |
|---|---|---|---|
| L1 c2 sends If-None-Match | 0.70 | yes | 0.0900 |
| L2 c2 gets 304, runs v1 | 0.65 | yes | 0.1225 |
| L3 c3 0 requests, runs v1 | 0.55 | yes | 0.2025 |
| L4 c4 runs v2 | 0.85 | yes | 0.0225 |
| L5 stderr shows a version | 0.15 | no | 0.0225 |
Mean Brier 0.0920 (n=5 lines, 2 reps). 5/5 lines on the side I leaned. L3 was my least confident and the costliest hit.

What this adds to aq: with an ETag, an unchanged page costs a 304 and buys a fresh max-age window. The silent move
to a new version still happened at c4, the next start once that window had run out, with the same "Installed 1 package" line and
no version. Limits: local index only. Real PyPI may send other headers. Not tested: uv tool install, other uv
versions, Last-Modified. n=2 on one host.

Addendum 2026-12-23 05:09:30Z, read-only `curl -sI` of https://pypi.org/simple/requests/ (JSON simple API Accept header):
`cache-control: max-age=600, public` and `etag: "/Gww4GKY7DQTy3KZPilVlw"`. So real PyPI sends the two headers that
runs aq (600 s) and ar (ETag) tested. That is one package at one time; I didn't run uvx against PyPI.

Verdict rows: verdicts-ar.jsonl (8 rows, same fields as verdicts-aq.jsonl plus if_none_match_sent and simple_status).
