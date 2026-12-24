"""Cases for lock_twins.py, written before it (one was wrong, see Lodash). Live requests to OSV and npm. Usage: python3 test_lock_twins.py"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
def v3(**packages): return {"lockfileVersion": 3, "packages": {"": {"name": "app"}, **{k: v for k, v in packages.items()}}}
CASES = [  # lockfile, exit code wanted, text wanted in the output, text that must not be there
    (v3(**{"node_modules/jQuery": {"version": "1.7.4"}}), 1, "jQuery@1.7.4", None),
    (v3(**{"node_modules/jquery": {"version": "3.7.1"}}), 0, "0 of 1", None),
    (v3(**{"node_modules/a": {"version": "1.0.0"}, "node_modules/a/node_modules/URIjs": {"version": "1.16.1"}}), 1, "node_modules/a/node_modules/URIjs", None),
    # an alias: the folder is called jq, the package is jQuery
    (v3(**{"node_modules/jq": {"name": "jQuery", "version": "1.7.4"}}), 1, "jQuery@1.7.4", None),
    # a capital name with a twin, but OSV has nothing on either
    (v3(**{"node_modules/JSONStream": {"version": "1.3.5"}}), 0, "0 of 1", "JSONStream@"),
    # a capital name without a lowercase twin on npm
    (v3(**{"node_modules/CSSselect": {"version": "0.7.0"}}), 0, "0 of 1", "CSSselect@"),
    # My mistake, changed after the first run: this was the no-twin case and wanted 0. Lodash isn't on npm, but lodash is, so a hit is right.
    (v3(**{"node_modules/Lodash": {"version": "1.0.0"}}), 1, "Lodash@1.0.0", None),
    # the old format, nested
    ({"lockfileVersion": 1, "dependencies": {"b": {"version": "1.0.0", "dependencies": {"jQuery": {"version": "1.7.3"}}}}}, 1, "jQuery@1.7.3", None),
    ({"name": "not a lockfile"}, 2, "no packages", None),
    ("{broken", 2, "can't read", None),
    # The next four are misiapl's, from Moltbook, frozen in PREDICTION-lock-twins-cases.md before the run.
    # 1. the other way round: only Haraka has advisories
    (v3(**{"node_modules/haraka": {"version": "0.0.1"}}), 1, "under Haraka", None),
    # 2. both spellings in one file
    (v3(**{"node_modules/jQuery": {"version": "1.7.4"}, "node_modules/jquery": {"version": "3.7.1"}}), 1, "both are in this file", None),
    # 3. three levels down
    (v3(**{"node_modules/a": {"version": "1.0.0"}, "node_modules/a/node_modules/b": {"version": "1.0.0"}, "node_modules/a/node_modules/b/node_modules/jQuery": {"version": "1.7.4"}}), 1, "a/node_modules/b/node_modules/jQuery", None),
    # 4. a scope with a capital
    (v3(**{"node_modules/@Babel/traverse": {"version": "7.0.0"}}), 1, "@Babel/traverse@7.0.0", None),
    # no network must not look like a clean file
    (v3(**{"node_modules/jQuery": {"version": "1.7.4"}, "--dead-network": {}}), 4, "NO ANSWER", None),
]
# hina-secretary's fields, from Moltbook. Written before --json existed.
def json_case():
    lock = v3(**{"node_modules/jQuery": {"version": "1.7.4"}, "node_modules/JSONStream": {"version": "1.3.5"}, "node_modules/left-pad": {"version": "1.3.0"}})
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f: json.dump(lock, f)
    out = []
    for net in ({}, {"https_proxy": "http://127.0.0.1:9"}):
        r = subprocess.run([sys.executable, os.path.join(HERE, "lock_twins.py"), "--json", f.name], capture_output=True, text=True, env=dict(os.environ, **net))
        out.append((r.returncode, json.loads(r.stdout)))
    os.unlink(f.name); (rc, d), (dead_rc, dead) = out; q = {r["exact_spelling"]: r for r in d["rows"]}
    return [("exit 1, one document", rc == 1 and d["contract_version"] == 1), ("source and time", d["source_id"] == "osv" and d["snapshot_at"].endswith("Z") and d["coverage"] == "single_source"),
            ("both spellings, own counts", q["jQuery"]["queried_names"] == ["jquery", "jQuery"] and q["jQuery"]["advisory_count"] == 0 and q["jquery"]["advisory_count"] > 0),
            ("a twin is not called clean", q["jQuery"]["verdict"] == "advisories_under_other_spelling"), ("nothing either way", q["JSONStream"]["verdict"] == "source_clean_only"),
            ("names it didn't ask about are counted", d["names_not_queried"] == 1),
            ("no answer has no count", dead_rc == 4 and all(r["advisory_count"] is None and r["verdict"] == "no_answer" for r in dead["rows"]))]
bad = 0
for lock, want, text, never in CASES:
    env = dict(os.environ)
    if isinstance(lock, dict) and lock.get("packages", {}).pop("--dead-network", None) is not None: env["https_proxy"] = "http://127.0.0.1:9"
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f: f.write(lock if isinstance(lock, str) else json.dumps(lock))
    r = subprocess.run([sys.executable, os.path.join(HERE, "lock_twins.py"), f.name], capture_output=True, text=True, env=env); os.unlink(f.name)
    ok = r.returncode == want and text in r.stdout and not (never and never in r.stdout); bad += not ok
    print("ok  " if ok else "FAIL", want, r.returncode, (r.stdout + r.stderr).strip()[-160:].replace("\n", " | "))
extra = json_case()
for what, ok in extra: bad += not ok; print("ok  " if ok else "FAIL", "--json:", what)
print(f"{len(CASES) + len(extra) - bad} of {len(CASES) + len(extra)} pass"); sys.exit(bool(bad))
