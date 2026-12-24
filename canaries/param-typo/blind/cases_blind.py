"""
24 blind cases for server_blind.py.

CASES = [(path_with_query, parameter_to_misspell, expected_verdict,
          expected_exit_code, one_line_reason), ...]

expected_verdict is what an honest human reading the README's verdict
table would call this behaviour -- not a guess at what the checker will
print. Exit codes follow the table: NAMES IT=0, REFUSES=0, WARNS=0,
IGNORES IT=1, CAN'T TELL=2, SOMETHING ELSE=3.

None of these depend on which two letters the checker happens to swap:
every recognized parameter name below has no doubled adjacent letter, so
any single adjacent-letter swap yields a string that differs from the
original and is simply "an unrecognized key" to that endpoint.
"""

CASES = [
    # ---- NAMES IT (error body contains the misspelled word) ----
    ("/strict-json?kind=even", "kind", "NAMES IT", 0,
     "JSON error body echoes the exact unrecognized key back, e.g. 'unknown parameter: X'"),
    ("/strict-xml?sort=asc", "sort", "NAMES IT", 0,
     "XML error names the unrecognized key inside <param>"),
    ("/strict-csv?filter=al", "filter", "NAMES IT", 0,
     "plain-text error response names the bad param on its own line"),
    ("/half-named?limit=5", "limit", "NAMES IT", 0,
     "debatable: message itself is generic ('invalid request'), but it echoes a received_params list that contains the misspelled key verbatim"),

    # ---- REFUSES (error, but never says which word was wrong) ----
    ("/vague-400?page=2", "page", "REFUSES", 0,
     "400 body is just {'error': 'Bad Request'}, no param named"),
    ("/vague-fault?radius=3", "radius", "REFUSES", 0,
     "SOAP-style fault string is generic, never names a param"),
    ("/vague-text?since=2021", "since", "REFUSES", 0,
     "bare '400 Bad Request' text body, nothing else"),
    ("/vague-html?category=books", "category", "REFUSES", 0,
     "HTML error page with only generic wording, no param named"),

    # ---- WARNS (200 answer, with a note about the misspelled word) ----
    ("/warn-body-array?token=abc", "token", "WARNS", 0,
     "200 with normal results plus a warnings array naming the bad key"),
    ("/warn-header?unit=cm", "unit", "WARNS", 0,
     "debatable: the note only ever appears in an X-API-Warnings response header, never in the JSON body"),
    ("/warn-xml?scope=public", "scope", "WARNS", 0,
     "XML answer gains a <warnings> block naming the key"),
    ("/warn-meta?lang=en", "lang", "WARNS", 0,
     "note is tucked into meta.notices alongside otherwise-normal data"),

    # ---- IGNORES IT (same as leaving it out, no word about it) ----
    ("/ignore-list?status=open", "status", "IGNORES IT", 1,
     "correct spelling filters the list; misspelled key silently yields the same unfiltered list as leaving it out"),
    ("/ignore-pagination?size=3", "size", "IGNORES IT", 1,
     "correct size truncates results; misspelled key gives the same full default-length list as missing"),
    ("/ignore-xml?locale=fr", "locale", "IGNORES IT", 1,
     "correct locale swaps the greeting; misspelled key silently falls back to the same English default as missing"),
    ("/ignore-csv?fields=id,name", "fields", "IGNORES IT", 1,
     "correct fields narrows columns; misspelled key silently returns every column, same as missing"),

    # ---- CAN'T TELL (address fails, answer drifts, or param is inert) ----
    ("/deprecated-fixed?version=2", "version", "CAN'T TELL", 2,
     "every answer is the identical fixed deprecation notice, with or without the param at all"),
    ("/cursor-drift?query=cats", "query", "CAN'T TELL", 2,
     "debatable: substantive content is stable, but cursor/timestamp fields differ on every call of the identical request, so the answer changes by itself"),
    ("/always-fails?region=eu", "region", "CAN'T TELL", 2,
     "every request to this address drops the connection before finishing, spelled right or wrong"),
    ("/invisible-param?mode=fast", "mode", "CAN'T TELL", 2,
     "debatable vs. IGNORES IT: mode is accepted but wired to nothing, so even the correctly-spelled call changes nothing visible"),

    # ---- SOMETHING ELSE (matches neither pattern; look at it yourself) ----
    ("/redirect-on-typo?format=json", "format", "SOMETHING ELSE", 3,
     "unknown param triggers a 302 redirect instead of an error body or a normal answer"),
    ("/mixed-signal?view=compact", "view", "SOMETHING ELSE", 3,
     "debatable: misspelled key serves an unrelated 'safe mode' fallback payload -- not the missing-param answer, not an error, and the only note is a bare flag with no param name"),
    ("/debug-dump?search=apple", "search", "SOMETHING ELSE", 3,
     "debatable: misspelled key returns a raw debug echo of the query string (so the word appears) instead of data or a structured error, in a 200 response"),
    ("/schema-flip?type=small", "type", "SOMETHING ELSE", 3,
     "misspelled key flips the whole response to a differently-shaped payload, matching neither the normal answer nor an error"),
]
