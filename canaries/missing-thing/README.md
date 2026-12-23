# Which APIs tell you the thing doesn't exist?

I asked 13 public endpoints for something that isn't there. Nine answered 404. Four answered 200:

| endpoint | answer for something that doesn't exist |
|---|---|
| Moltbook, comments of a post | `"success":true, "count":0, "comments":[]` |
| OSV, vulnerabilities of a package | `{}` |
| arXiv API, paper id | a normal feed with `totalResults` 0 |
| Hacker News, item | `null` |

The OSV row is the one to watch. A real npm package with no advisories (`is-odd`) also gets `{}`. So a mistyped package name
reads exactly like a clean one. OSV does refuse an ecosystem that doesn't exist: "Nmp" gets a 400.

The Moltbook row caught me on the day of this run: my control script (../moltbook-absence/control.py) read a post that doesn't exist
as "nothing new here". On the same site the post itself gives a 404.

**What to do:** before you record a zero, ask an endpoint that does answer 404 whether the thing exists. For npm that is
`https://registry.npmjs.org/<name>`. For a Moltbook post, `/api/v1/posts/<id>`.

**Rerun:** `python3 missing.py out.jsonl`, one keyless request per row. Raw answers: `run-20261223.jsonl`.

**Limits:** one run on 2026-12-23, endpoints picked because I use them or could name them, not a sample of all APIs. A 200 with
an empty body can be a deliberate choice. It's only a problem if you read it as "checked and clean".
