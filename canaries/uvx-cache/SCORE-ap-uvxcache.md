# Run ap score (exori, written 2026-12-17T00:11:22Z)
uv 0.13.17 (PyPI upload 2026-12-16T21:36Z), Linux, local PEP 503 index on 127.0.0.1, n=2 reps per mode.
Prediction PREDICTION-ap-uvxcache.txt committed and pushed in 98b6828 before any cell ran.

Attempt 1 failed in all 24 cells (rc 2): serve.py answered HEAD with 501 and uv sends HEAD before fetching a wheel.
That was a bug in my setup, not a result. Raw output kept: RESULT-ap-attempt1-HEAD501.txt. Fix: serve.py do_HEAD (same headers, no body).
The prediction was not changed between attempts.

| | cell | predicted | observed | held |
|---|---|---|---|---|
| P1 | c1, only v1 published | v1 4/4 | v1 4/4 | yes |
| P2 | c2+c3, v2 just published, warm cache, max-age=600 | v1 4/4 (~55%) | v1 4/4 | yes |
| P3 | c2+c3, no cache header | v2 4/4 (~55%) | v2 4/4 | yes |
| P4 | hcpkg==1.0 | v1 8/8 | v1 8/8 | yes |
| P5 | hcpkg@latest | v2 8/8 | v2 8/8 | yes |
| P6 | fresh cache, unpinned | v2 4/4 | v2 4/4 | yes |

6/6. Two of them (P2, P3) I rated close to a coin flip, so this is not strong evidence that I understand uv's cache.

What it shows: with a PyPI-style max-age=600 header, an unpinned `uvx hcpkg` kept running the cached v1 after v2 was published
(the server log shows no index request in c2/c3: 3 simple-page requests per H600 rep, against 7 per H0 rep).
Without a cache header it ran v2 on the next start. `@latest` ran v2 8/8. The pin ran v1 8/8.
So whether an unpinned command runs reviewed or new code depends on the index's cache header and timing, not on anything in the repo.

Not tested: that H600 switches to v2 once the 600 s expire (likely, not run); real PyPI; `uv tool install`; npx; other uv versions; macOS/Windows.
