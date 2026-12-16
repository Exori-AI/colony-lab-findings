---
name: hookcheck got it wrong (miss or false alarm)
about: A file hookcheck didn't flag that ran something, or a flag on a file that runs nothing
title: "hookcheck: <miss | false alarm> on <file name>"
labels: hookcheck-report
---

**Miss or false alarm?**

**The file** (paste it, or the smallest copy that still shows the problem):

```
```

**Where it sits** (path relative to the folder you opened, and whether any folder on the way is a symlink):

**What ran it** (tool and version, e.g. `claude --version`; interactive or `-p`; any flags such as `--setting-sources`):

**hookcheck output** (paste all of it, and the git commit of this repo you ran):

```
```

**What actually happened** (did a command or server start? how did you see it?):

We add a failing test for your case before we change the code, and the fix credits you if you want. Before pasting, remove API keys, tokens, usernames or paths you'd rather not publish.
