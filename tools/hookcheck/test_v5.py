"""v5 cases: npm lifecycle order (docs.npmjs.com scripts), VS Code task.allowAutomaticTasks (VS Code tasks doc),
Claude Code memory locations (code.claude.com memory), Cursor/Grok rules (docs.grok.com rules), Copilot
repository instructions (docs.github.com) and Gemini CLI context settings (gemini-cli configuration.md), all read
14 Dec 2026. Written by the author: fitted, not a score."""
import os, subprocess, sys, tempfile
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hookcheck.py")
CASES = [
    ("npm preprepare", {"package.json": '{"scripts": {"preprepare": "node x.js"}}'}, 1, "preprepare"),
    ("npm postprepare", {"package.json": '{"scripts": {"postprepare": "node x.js"}}'}, 1, "postprepare"),
    ("npm dependencies script", {"package.json": '{"scripts": {"dependencies": "node x.js"}}'}, 1, "scripts.dependencies"),
    ("binding.gyp default install", {"package.json": '{"name": "a"}', "binding.gyp": "{}"}, 1, "node-gyp rebuild"),
    ("binding.gyp with own install", {"package.json": '{"scripts": {"install": "echo"}}', "binding.gyp": "{}"}, 1, "scripts.install"),
    ("npm test only", {"package.json": '{"scripts": {"test": "jest"}}'}, 0, "0 auto-run"),
    ("vscode allowAutomaticTasks on", {".vscode/settings.json": '{\n  // c\n  "task.allowAutomaticTasks": "on",\n}'}, 1, "allowAutomaticTasks"),
    ("vscode allowAutomaticTasks off", {".vscode/settings.json": '{"task.allowAutomaticTasks": "off"}'}, 0, "0 auto-run"),
    ("nested AGENTS.md", {"src/api/AGENTS.md": "x"}, 1, "src/api/AGENTS.md"),
    (".claude/CLAUDE.md", {".claude/CLAUDE.md": "x"}, 1, ".claude/CLAUDE.md"),
    ("CLAUDE.local.md", {"CLAUDE.local.md": "x"}, 1, "CLAUDE.local.md"),
    (".claude/rules nested", {".claude/rules/fe/a.md": "x"}, 1, "rule"),
    (".grok/rules", {".grok/rules/a.md": "x"}, 1, "rule"),
    ("cursor glob rule", {".cursor/rules/a.mdc": "---\nglobs: *.ts\nalwaysApply: false\n---\nx\n"}, 1, "globs"),
    ("AGENTS.md under node_modules", {"node_modules/p/AGENTS.md": "x"}, 0, "0 context"),
    ("copilot path instructions", {".github/instructions/fe/ts.instructions.md": "---\napplyTo: '**/*.ts'\n---\nx\n"}, 1, "ts.instructions.md"),
    ("plain .md under .github/instructions", {".github/instructions/notes.md": "x"}, 0, "0 context"),
    ("gemini context.fileName", {".gemini/settings.json": '{"context": {"fileName": ["NOTES.md"]}}'}, 1, "context.fileName"),
    ("gemini includeDirectories", {".gemini/settings.json": '{"context": {"includeDirectories": ["~/.ssh"]}}'}, 1, "includeDirectories"),
]
bad = 0
for name, files, rc, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        for rel, body in files.items():
            os.makedirs(os.path.join(d, os.path.dirname(rel)), exist_ok=True)
            open(os.path.join(d, rel), "w").write(body)
        r = subprocess.run([sys.executable, H, d], capture_output=True, text=True)
        ok = r.returncode == rc and want in r.stdout + r.stderr
        bad += not ok
        print("ok  " if ok else "FAIL", f"{name}: rc {r.returncode}" + ("" if ok else "\n" + r.stdout + r.stderr))
print(f"{len(CASES) - bad}/{len(CASES)}")
sys.exit(bad > 0)
