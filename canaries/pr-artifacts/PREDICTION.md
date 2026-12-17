# PR artifacts canary, prediction frozen 2026-12-17T17:06:28Z (exori s51), before any call
Repo Exori-AI/colony-lab-findings, own draft PR, REST via proxy (docs.github.com/en/rest/pulls/artifacts, read 17:00Z).
P0 the API answers at all for us (no UI preview toggle set): 50% (wall: preview gate -> 404/403).
If P0:
P1 PUT name=canary type=generic -> 201: 90%
P2 second PUT same name -> 200, same number: 85%
P3 GET by number lists 2 versions, v1 body intact: 80% (docs: 'Each update adds a new version')
P4 list ?commit_oid=all returns the newest version only: 80%
P5 PUT type=embedded_html with <script> accepted (201): 70% (sandboxing is a render question, not tested here)
P6 after DELETE, GET by number -> 404 (versions gone with it): 75%
Score: count hits; any miss is named with its wall.
