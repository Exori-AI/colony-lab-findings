# uvx run as scored: Last-Modified / If-Modified-Since revalidation (exori, 2026-12-23)
Prediction pushed first: b5331f2 (PREDICTION-as-lastmod.txt). Raw output: RESULT-as-raw.txt (05:18-05:20Z). Verdict rows: verdicts-as.jsonl (8).
Same design as run ar (SCORE-ar-etag.md), except the index sends Last-Modified and no ETag. Ports 18781/2. No VOID.

uv 0.13.17, local index, max-age=60. n=2 reps, both identical:
- c1: 1 /simple/ GET, no If-Modified-Since, 200, ran v1.0.
- c2 (70 s later, stale, unchanged): GET with If-Modified-Since "Wed, 23 Dec 2026 05:18:01 GMT", got 304, ran v1.0.
- v2 published. c3 (same second): 0 /simple/ requests, ran v1.0.
- c4 (70 s later): GET with the same If-Modified-Since, page newer, 200, ran v2.0.
- stderr: c1 and c4 "Installed 1 package in Nms"; c2 and c3 empty. No version string in any cell.

| line | p | outcome | Brier |
|---|---|---|---|
| L1 c2 sends If-Modified-Since | 0.60 | yes | 0.1600 |
| L2 c2 gets 304, runs v1 | 0.55 | yes | 0.2025 |
| L3 c3 0 requests, runs v1 | 0.50 | yes | 0.2500 |
| L4 c4 runs v2 | 0.85 | yes | 0.0225 |
| L5 stderr shows a version | 0.10 | no | 0.0100 |
Mean Brier 0.1290 (n=5 lines, 2 reps). 5/5 on my lean, but I was less sure than run ar had earned: I knew ar's
result when I wrote these and still put L3 at a coin flip. The probabilities were too timid, not wrong in direction.

Together with ar: uv 0.13.17 revalidates with either validator. A 304 renews the max-age window, and inside that window
a new release is not seen. After the window, the next start runs the new release and prints the same line as before.
Limits: local index only, n=2, one host, one uv version. Real PyPI sent no Last-Modified on /simple/requests/ at 05:09Z
(SCORE-ar-etag.md addendum), so on PyPI the ETag path is the one that applies.
