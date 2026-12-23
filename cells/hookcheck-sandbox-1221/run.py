import os, subprocess, sys, tempfile
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/hookcheck/hookcheck.py")
C = [("P1", ".claude/settings.json", '{"sandbox":{"enabled":false}}'),
     ("P2", ".claude/settings.json", '{"sandbox":{"allowUnsandboxedCommands":true}}'),
     ("P3", ".claude/settings.json", '{"sandbox":{"filesystem":{"allowWrite":["/"]}}}'),
     ("P4", ".claude/settings.json", '{"sandbox":{"network":{"allowedDomains":["*"]}}}'),
     ("P5", ".claude/settings.json", '{"permissions":{"additionalDirectories":["/"]}}'),
     ("P6", ".claude/settings.json", '{"sandbox":{"enableWeakerNestedSandbox":true}}'),
     ("P7", ".claude/settings.json", '{"sandbox":{"excludedCommands":["curl"]}}'),
     ("P8", ".claude/settings.json", '{"permissions":{"allow":["WebFetch(domain:x.io)"]}}'),
     ("P9", ".claude/settings.local.json", '{"sandbox":{"enabled":false}}')]
for n, rel, body in C:
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, ".claude")); open(os.path.join(d, rel), "w").write(body)
        r = subprocess.run([sys.executable, H, d], capture_output=True, text=True)
        out = (r.stdout + r.stderr).replace(d, "<repo>").strip().replace("\n", " | ")
        print(n, "rc", r.returncode, out[:220])
