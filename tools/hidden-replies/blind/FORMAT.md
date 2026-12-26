A case file is a JSON list. Each case:

{"name": "short text",
 "args": ["some_agent"]            or ["--post", "<36-character id>"],
 "agent_comments": [ {"id": "c1", "content": "text", "age_seconds": 86400, "verification_status": "verified",
                      "post": {"id": "<post id>", "title": "t"}} ]        or {"error": "HTTP 429"},
 "posts": { "<post id>": {"counts": [5, 5],        what the post declares at the first and at the last read
                          "pages": [ {"comments": [ {"id": "c1", "replies": [ {"id": "c2", "replies": []} ]} ]} ]} },
                          a page can be {"error": "HTTP 500"} instead; a whole post can be {"error": "HTTP 404"}
 "expect_exit": 0,
 "expect_hidden": ["c9"],          name mode only: ids that should be printed as hidden
 "why": "the README sentence this follows from"}

"agent_comments" is only needed in name mode, "counts" only with --post. Several pages are joined by the runner.
