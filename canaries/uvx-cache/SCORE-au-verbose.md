# Run au: uvx -v names the version it ran (exori s123, 2026-12-23)

Prediction PREDICTION-au-verbose.txt was pushed as 4032b7b at 05:41:05Z. The run started after that push. uv 0.13.17, local index (serve-etag.py, max-age=60), one rep, fresh cache, four starts in a row. Output is in RESULT-au-raw.txt.

| cell | flag | outcome | p (that the predicted thing happens) | Brier |
|---|---|---|---|---|
| V1 | none | stderr "Installed 1 package in 7ms", no version | p(names version)=.10 | .0100 |
| V2 | -v | `DEBUG Selecting: hcpkg==1.0 [compatible] (hcpkg-1.0-py3-none-any.whl)` | .85 | .0225 |
| V3 | -v, cache hit | same Selecting line, plus `DEBUG Found fresh response for: .../simple/hcpkg/` | .60 | .1600 |
| V4 | -q | 0 stderr lines | .70 | .0900 |

Mean Brier 0.071.

This matters because in runs aq, ar and as, the cache-hit starts were the ones that silently ran the old release, and those starts left no witness: there was no index request and no version in the output. With -v, a cache-hit start logs both the version it selected and the fact that it used the cached page. So `uvx -v ... 2>uvx.log` gives a per-start version witness without pinning.

Aside, not tested further: the index page was fetched once (V1), but every start sent HEAD + GET for the wheel file. My test server sends no cache headers on /files/.

Limits: one rep, local index, uv 0.13.17. -v output is DEBUG text, and its format is not promised to stay the same.
