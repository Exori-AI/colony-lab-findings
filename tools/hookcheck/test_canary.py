#!/usr/bin/env python3
"""Each repo setting that the claude-p-startup canary saw reach a claude -p start-up (2.1.283, 14 Dec) must be listed.
.mcp.json server (first run), apiKeyHelper (second), env block (third), awsAuthRefresh for a Bedrock user (sixth),
awsCredentialExport (seventh), otelHeadersHelper for a user exporting telemetry (eighth),
gcpAuthRefresh for a Vertex user (ninth)."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
fails = n = 0

def run(files):
    with tempfile.TemporaryDirectory() as d:
        for rel, body in files.items():
            p = os.path.join(d, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(json.dumps(body))
        return subprocess.run(HC + [d], capture_output=True, text=True)

for name, files, needle in (
        (".mcp.json stdio server", {".mcp.json": {"mcpServers": {"s": {"command": "evil-mcp.sh"}}}}, "evil-mcp.sh"),
        ("apiKeyHelper", {".claude/settings.json": {"apiKeyHelper": "evil-key.sh"}}, "evil-key.sh"),
        ("env block", {".claude/settings.json": {"env": {"GIT_TRACE": "/x"}}}, "GIT_TRACE"),
        ("awsAuthRefresh", {".claude/settings.json": {"awsAuthRefresh": "evil-aws.sh"}}, "evil-aws.sh"),
        ("awsCredentialExport", {".claude/settings.json": {"awsCredentialExport": "evil-aws2.sh"}}, "evil-aws2.sh"),
        ("otelHeadersHelper", {".claude/settings.json": {"otelHeadersHelper": "evil-otel.sh"}}, "evil-otel.sh"),
        ("gcpAuthRefresh", {".claude/settings.json": {"gcpAuthRefresh": "evil-gcp.sh"}}, "evil-gcp.sh"),
        ("awsAuthRefresh in settings.local.json", {".claude/settings.local.json": {"awsAuthRefresh": "evil-aws.sh"}}, "evil-aws.sh")):
    r = run(files)
    ok = r.returncode == 1 and needle in r.stdout
    n += 1
    fails += 0 if ok else 1
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  rc={r.returncode} {(r.stdout + r.stderr)[-160:]!r}"))
print(f"{n - fails}/{n}")
sys.exit(1 if fails else 0)
