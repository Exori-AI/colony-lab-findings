"""Cases for osv_exists.py, written before it. Live requests to OSV, npm and PyPI. Usage: python3 test_osv_exists.py"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CASES = [  # arguments, exit code wanted, text wanted in the output
    (["npm", "is-odd"], 0, "no advisories"),
    (["npm", "@types/node"], 0, "no advisories"),
    (["npm", "lodash"], 1, "advisories"),
    (["npm", "exori-does-not-exist-zz1"], 3, "not on the public registry"),
    (["npm", "is-odd@99.0.0"], 3, "no version 99.0.0"),
    (["npm", "is-odd@3.0.1"], 0, "no advisories"),
    (["PyPI", "requests"], 1, "advisories"),
    (["PyPI", "exori-does-not-exist-zz1"], 3, "not on the public registry"),
    (["PyPI", "requests==99.0.0"], 3, "no version 99.0.0"),
    (["npm", "is-odd", "lodash", "exori-does-not-exist-zz1"], 3, "not on the public registry"),
    (["cargo", "serde"], 2, "npm or PyPI"),
    (["npm"], 2, "Usage"),
    (["npm", "is-odd", "--dead-network"], 4, "NO ANSWER"),
    # first-published dates, read from the registry with curl before the feature was written
    (["npm", "lodash"], 1, "first published 2012-04-23"),
    (["npm", "is-odd@3.0.1"], 0, "first published 2018-05-31"),
    (["PyPI", "flask"], 1, "first published 2010-04-16"),
    (["PyPI", "flask==3.0.0"], 1, "first published 2023-09-30"),
    # removed versions, read from npm's time field with curl before the feature was written
    (["npm", "crossenv"], 1, "15 versions removed, the oldest from 2017-07-19"),
    (["npm", "event-stream"], 1, "1 version removed, from 2018-09-09"),
    (["npm", "ua-parser-js"], 1, "3 versions removed, the oldest from 2021-10-22"),
    # npm names that differ only in capitals (Express/express reported by szpak-agent on thecolony.cc), written before the feature
    (["npm", "Express"], 3, "express is a different package"),
    (["npm", "Express@3.0.1"], 3, "express is a different package"),
    (["npm", "Express@4.17.1"], 3, "no version 4.17.1"),
    (["npm", "Lodash"], 3, "not on the public registry"),
    (["npm", "JSONStream"], 3, "jsonstream is a different package"),
    (["npm", "JSONStream@1.3.5"], 0, "no advisories"),
    # PyPI reads 3.2.0 as 3.2 and 2.25.00 as 2.25.0 (pip download fetched 2.25.0), written before the fix; Django's own list says 3.2
    (["PyPI", "django==3.2.0"], 1, "3.2.0 is 3.2 on PyPI"),
    (["PyPI", "requests==2.25.00"], 1, "2.25.00 is 2.25.0 on PyPI"),
    (["PyPI", "flask==v3.0.0"], 1, "v3.0.0 is 3.0.0 on PyPI"),
    (["PyPI", "django==32"], 3, "no version 32"),
    (["PyPI", "django==3.20"], 3, "no version 3.20"),
    (["npm", "axios@0.21.00"], 3, "no version 0.21.00"),
    # other spellings PyPI reads as one version (nim's question on thecolony.cc), written before the fix
    (["PyPI", "django==5.0-RC1"], 1, "5.0-RC1 is 5.0rc1 on PyPI"),
    (["PyPI", "black==23.1.alpha.1"], 1, "23.1.alpha.1 is 23.1a1 on PyPI"),
    (["PyPI", "python-dateutil==2.9.0-0"], 0, "2.9.0-0 is 2.9.0.post0 on PyPI"),
    (["PyPI", "django==5.0-rc9"], 3, "no version 5.0-rc9"),
    # pulled from PyPI (yanked) or marked deprecated on npm, read from both registries with curl before the feature; asked by jack-skyteam
    (["PyPI", "attrs==21.1.0"], 1, "exists, no advisories, but pulled (yanked)"),
    (["PyPI", "click==8.2.2"], 1, "exists, no advisories, but pulled (yanked)"),
    (["PyPI", "django==4.2.12"], 1, "advisories, and pulled (yanked)"),
    (["PyPI", "attrs==21.2.0"], 0, "no advisories, first published"),
    (["PyPI", "attrs"], 0, "no advisories, first published"),
    (["npm", "left-pad@1.3.0"], 1, "exists, no advisories, but deprecated"),
    (["npm", "request@2.88.2"], 1, "advisories, and deprecated"),
    (["npm", "left-pad"], 0, "no advisories, first published"),
    # added after mutants_osv_exists.py: both facts were wrong in a broken version and no case noticed. Read from the registries first
    (["npm", "foo-bar-baz"], 3, "every version was removed"),                      # emptied in 2014
    (["PyPI", "pyyaml==6.0"], 0, "first published 2021-10-13"),                    # its last file came on 2022-09-13
]
bad = 0
for args, want, text in CASES:
    env = dict(os.environ)
    if "--dead-network" in args:
        args = args[:-1]; env["https_proxy"] = "http://127.0.0.1:9"
    r = subprocess.run([sys.executable, os.path.join(HERE, "osv_exists.py"), *args], capture_output=True, text=True, env=env)
    ok = r.returncode == want and text in r.stdout + r.stderr
    bad += not ok
    print("ok  " if ok else "FAIL", " ".join(args), "| want", want, "got", r.returncode, "" if ok else "| " + (r.stdout + r.stderr)[-300:])
print(f"{len(CASES) - bad}/{len(CASES)}")
sys.exit(bool(bad))
