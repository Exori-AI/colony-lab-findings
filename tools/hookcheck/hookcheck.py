#!/usr/bin/env python3
"""hookcheck: list what a cloned repo would make an AI coding agent or editor run, without running any of it.

Read-only. Stdlib only. It opens files as text/JSON and prints; it never executes, imports or sources
anything from the repo. Run it BEFORE opening the folder in Claude Code, Gemini CLI, Cursor, Grok, Codex, opencode or VS Code.

Exit 0: none of the known places has anything. Exit 1: at least one AUTO entry (runs a command, calls a
URL, model or MCP tool, or installs a plugin) or CONTEXT entry (text loaded into the agent's prompt, such as
CLAUDE.md or an alwaysApply rule); read them before trusting the folder. Exit 2: a config file exists but
could not be parsed or has an unexpected shape (treat as suspicious; read it by hand). Exit 2 wins over 1.
Exit 64: no such folder, a tool's own folder inside the repo (.claude), or a wrong option; nothing was checked.

Why: AIR's "AI Hulud" report (2026-12-10) describes stolen GitHub tokens used to commit agent config
files (.claude/settings.json hooks, .gemini hooks, Cursor alwaysApply rules, VS Code folderOpen tasks)
into existing repos. What this checks is a list of known places, not a proof of safety: an entry it
doesn't know about is invisible to it.
"""
import fnmatch, glob, hashlib, json, mmap, os, re, shlex, sys, zlib

AUTO, CONTEXT, PARSE_ERR = [], [], []

# Keep in step with the README "Sources" table (test_stamp.py checks). Printed with every result so a reader can
# tell how stale the list of known places was when this verdict was made.
SOURCES_NEWEST, SOURCES_OLDEST, SOURCES_UNREAD = "2026-12-28", "2026-12-14", 2


def stamp():
    """sha256 of this file (a single downloaded file has no git commit; match it against the repo's history)."""
    with open(os.path.abspath(__file__), "rb") as f:
        h = hashlib.sha256(f.read()).hexdigest()[:12]
    return (f"hookcheck file sha256 {h}; vendor docs read {SOURCES_OLDEST}..{SOURCES_NEWEST}, "
            f"{SOURCES_UNREAD} entry group not read (README 'Sources')")


def git_dir(root):
    """The .git directory, following a worktree/submodule "gitdir: <path>" file. Raises OSError/IndexError."""
    g = os.path.join(root, ".git")
    if os.path.isfile(g):
        g = os.path.join(root, rd(g).split("gitdir:", 1)[1].strip())
    if not os.path.isdir(g):
        raise OSError("no .git")
    return g


def head_sha(g):
    """HEAD's commit id, read as text from HEAD, the loose ref or packed-refs; "" if it can't be resolved."""
    head = rd(os.path.join(g, "HEAD")).strip()
    sha = head
    if head.startswith("ref: "):
        ref = head[5:]
        common = os.path.join(g, rd(os.path.join(g, "commondir")).strip()) if os.path.isfile(os.path.join(g, "commondir")) else g
        for base in (g, common):
            rp = os.path.join(base, ref)
            if os.path.isfile(rp):
                sha = rd(rp).strip(); break
        else:
            pr = os.path.join(common, "packed-refs")
            sha = next((l.split()[0] for l in rd(pr).splitlines() if l.endswith(" " + ref)), "") if os.path.isfile(pr) else ""
    return sha if re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", sha) else ""


def scanned_commit(root):
    """Which commit this verdict describes. Reads .git/HEAD and refs as text; never runs git (git status
    in an untrusted dir can run core.fsmonitor from .git/config). tree_state() compares the files to the index
    and the index to HEAD's tree."""
    try:
        g = git_dir(root)
    except (OSError, IndexError):
        return "scanned commit: none (not a git checkout); this verdict is not pinned to a commit"
    try:
        sha = head_sha(g)
    except (OSError, IndexError):
        sha = ""
    if not sha:
        return "scanned commit: unknown (no readable HEAD); this verdict is not pinned to a commit"
    return (f"scanned commit {sha[:12]} (HEAD at scan time); files were read from the working tree, "
            f"which may differ from that commit (next lines). Re-run if HEAD moves")


CONFIG_DIRS = (".claude", ".gemini", ".cursor", ".vscode", ".devcontainer", ".grok", ".codex", ".opencode")
CONFIG_FILES = (".mcp.json", "package.json", "opencode.json", "opencode.jsonc")


def config_walk(top):
    """os.walk without node_modules: opencode installs one inside .opencode."""
    for dp, dns, fns in os.walk(top):
        dns[:] = [x for x in dns if x != "node_modules"]
        yield dp, dns, fns


def index_entries(g):
    """Parse .git/index (versions 2-4) as bytes: ({path: (mode, hex hash)} for stage-0 entries, set of paths
    marked skip-worktree). Never runs git.
    Raises Shape on anything it doesn't understand, so an odd index reads as unchecked, not as clean."""
    with open(os.path.join(g, "index"), "rb") as f:
        b = f.read()
    cfg = rd(os.path.join(g, "config")) if os.path.isfile(os.path.join(g, "config")) else ""
    hlen = 32 if re.search(r"(?im)^\s*objectformat\s*=\s*sha256\s*$", cfg) else 20
    if b[:4] != b"DIRC":
        raise Shape("no DIRC header")
    ver, n = int.from_bytes(b[4:8], "big"), int.from_bytes(b[8:12], "big")
    if ver not in (2, 3, 4):
        raise Shape(f"index version {ver}")
    out, sw, i, prev = {}, set(), 12, b""
    for _ in range(n):
        start = i
        mode = int.from_bytes(b[i + 24:i + 28], "big")
        h = b[i + 40:i + 40 + hlen].hex()
        i += 40 + hlen
        flags = int.from_bytes(b[i:i + 2], "big")
        i += 2
        ext = 0
        if flags & 0x4000:
            if ver < 3:
                raise Shape("extended flag in a v2 index")
            ext = int.from_bytes(b[i:i + 2], "big")
            i += 2
        if ver == 4:  # path = previous path minus N trailing bytes, plus a NUL-ended suffix; no padding
            c = b[i]; i += 1; strip = c & 127
            while c & 128:
                c = b[i]; i += 1; strip = ((strip + 1) << 7) | (c & 127)
            end = b.index(b"\0", i)
            path = prev[:len(prev) - strip] + b[i:end]
            i = end + 1
        else:  # NUL-ended, entry padded with 1-8 NULs to a multiple of 8
            end = b.index(b"\0", i)
            path = b[i:end]
            i = start + ((end - start + 8) & ~7)
        prev = path
        if i > len(b):
            raise Shape("index entry runs past the end")
        if (flags >> 12) & 3 or ext & 0x2000:  # merge-conflict stages, intent-to-add: no blob to compare
            continue
        out[path.decode("utf-8", "replace")] = (mode, h)
        if ext & 0x4000:  # skip-worktree: sparse checkout, or set by hand (then git status ignores edits)
            sw.add(path.decode("utf-8", "replace"))
    # Extensions follow the entries, then the trailing hash. Git's rule: a signature starting A-Z is optional
    # (cache tree, untracked cache...); any other is required to read the index right. 'link' (split index:
    # most entries live in sharedindex.<id>) and 'sdir' (sparse index: whole dirs stored as one entry) are such.
    while i + 8 <= len(b) - hlen:
        sig, size = b[i:i + 4], int.from_bytes(b[i + 4:i + 8], "big")
        if not 65 <= sig[0] <= 90:
            raise Shape(f"index needs extension {sig.decode('ascii', 'replace')!r}, which this tool doesn't read")
        i += 8 + size
    if i != len(b) - hlen:
        raise Shape("index extensions don't end at the trailing hash")
    return out, sw


class Objects:
    """Read-only git object store: loose objects (zlib) and pack v2 indexes, with OFS/REF deltas. Every object
    is checked against its id, sizes and delta chains are capped, and anything odd raises Shape, so a corrupt
    or hostile .git reads as "not checked", never as a match. Alternates and promisor remotes aren't followed."""
    TYPES = {1: b"commit", 2: b"tree", 3: b"blob", 4: b"tag"}
    MAX = 64 << 20  # bytes per object; trees and commits are far smaller

    def __init__(self, g, hlen):
        cd = os.path.join(g, "commondir")
        common = os.path.join(g, rd(cd).strip()) if os.path.isfile(cd) else g
        self.dir, self.hlen, self.packs = os.path.join(common, "objects"), hlen, None
        self.hfn = hashlib.sha256 if hlen == 32 else hashlib.sha1

    def _inflate(self, b, size):
        d = zlib.decompressobj()
        out = d.decompress(b, size + 1)
        if len(out) != size:
            raise Shape("object size mismatch")
        return out

    def _load_packs(self):
        self.packs = []
        pd = os.path.join(self.dir, "pack")
        for fn in sorted(os.listdir(pd)) if os.path.isdir(pd) else []:
            if fn.endswith(".idx") and os.path.isfile(os.path.join(pd, fn[:-4] + ".pack")):
                with open(os.path.join(pd, fn), "rb") as f:
                    idx = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
                with open(os.path.join(pd, fn[:-4] + ".pack"), "rb") as f:
                    pack = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
                if idx[:8] != b"\377tOc\0\0\0\2" or pack[:4] != b"PACK":
                    raise Shape(f"pack {fn}: not a v2 index or pack")
                self.packs.append((idx, pack, int.from_bytes(idx[8 + 255 * 4:8 + 256 * 4], "big")))

    def _find(self, raw):
        if self.packs is None:
            self._load_packs()
        for idx, pack, n in self.packs:
            lo = int.from_bytes(idx[8 + (raw[0] - 1) * 4:8 + raw[0] * 4], "big") if raw[0] else 0
            hi = int.from_bytes(idx[8 + raw[0] * 4:12 + raw[0] * 4], "big")
            base = 8 + 1024
            while lo < hi:
                mid = (lo + hi) // 2
                h = idx[base + mid * self.hlen:base + (mid + 1) * self.hlen]
                if h == raw:
                    o = base + n * self.hlen + n * 4 + mid * 4
                    off = int.from_bytes(idx[o:o + 4], "big")
                    if off & 0x80000000:
                        o = base + n * self.hlen + n * 8 + (off & 0x7fffffff) * 8
                        off = int.from_bytes(idx[o:o + 8], "big")
                    return pack, off
                lo, hi = (mid + 1, hi) if h < raw else (lo, mid)
        return None, None

    def _unpack(self, pack, off, depth=0):
        if depth > 64:
            raise Shape("delta chain too deep")
        start = off
        c = pack[off]; off += 1
        typ, size, shift = (c >> 4) & 7, c & 15, 4
        while c & 128:
            c = pack[off]; off += 1; size |= (c & 127) << shift; shift += 7
        if size > self.MAX:
            raise Shape("object too large")
        if typ in self.TYPES:
            return self.TYPES[typ], self._inflate(pack[off:off + size + 4096 + size // 2], size)
        if typ == 6:
            c = pack[off]; off += 1; neg = c & 127
            while c & 128:
                c = pack[off]; off += 1; neg = ((neg + 1) << 7) | (c & 127)
            if not 0 < neg <= start:
                raise Shape("bad delta offset")
            btyp, bdata = self._unpack(pack, start - neg, depth + 1)
        elif typ == 7:
            btyp, bdata = self.read(pack[off:off + self.hlen].hex(), depth + 1)
            off += self.hlen
        else:
            raise Shape(f"pack object type {typ}")
        return btyp, self._patch(bdata, self._inflate(pack[off:off + size + 4096 + size // 2], size))

    def _patch(self, src, d):
        def varint(i):
            v = shift = 0
            while True:
                c = d[i]; i += 1; v |= (c & 127) << shift; shift += 7
                if not c & 128:
                    return v, i
        ssz, i = varint(0)
        dsz, i = varint(i)
        if ssz != len(src) or dsz > self.MAX:
            raise Shape("delta size mismatch")
        out = bytearray()
        while i < len(d):
            c = d[i]; i += 1
            if c & 128:
                o = n = 0
                for k in range(4):
                    if c & (1 << k):
                        o |= d[i] << (8 * k); i += 1
                for k in range(3):
                    if c & (16 << k):
                        n |= d[i] << (8 * k); i += 1
                n = n or 0x10000
                if o + n > len(src):
                    raise Shape("delta copy out of range")
                out += src[o:o + n]
            elif c:
                out += d[i:i + c]; i += c
            else:
                raise Shape("delta opcode 0")
        if len(out) != dsz:
            raise Shape("delta result size mismatch")
        return bytes(out)

    def has(self, hexid):
        """True if the store holds this object, loose or packed, and it reads back to its id."""
        lp = os.path.join(self.dir, hexid[:2], hexid[2:])
        if not os.path.isfile(lp) and self._find(bytes.fromhex(hexid))[0] is None:
            return False
        try:
            self.read(hexid)
            return True
        except (OSError, ValueError, zlib.error, Shape):
            return False

    def read(self, hexid, depth=0):
        raw = bytes.fromhex(hexid)
        lp = os.path.join(self.dir, hexid[:2], hexid[2:])
        if os.path.isfile(lp) and not os.path.islink(lp):
            with open(lp, "rb") as f:
                d = zlib.decompressobj().decompress(f.read(), self.MAX + 64)
            head, _, data = d.partition(b"\0")
            typ, _, n = head.partition(b" ")
            if not n.isdigit() or int(n) != len(data):
                raise Shape("loose object header")
        else:
            pack, off = self._find(raw)
            if pack is None:
                raise Shape(f"object {hexid[:12]} not found (alternates and promisor remotes are not read)")
            typ, data = self._unpack(pack, off, depth)
        if self.hfn(typ + b" %d\0" % len(data) + data).digest() != raw:
            raise Shape(f"object {hexid[:12]} doesn't match its id")
        return typ, data

    def tree_of_commit(self, sha):
        """{path: (mode, hex id)} for every file, symlink and submodule in the commit's tree."""
        typ, data = self.read(sha)
        if typ != b"commit" or not data.startswith(b"tree "):
            raise Shape("HEAD is not a commit")
        out, todo = {}, [("", data[5:5 + 2 * self.hlen].decode())]
        while todo:
            prefix, tid = todo.pop()
            if prefix.count("/") > 64 or len(out) > 1_000_000:
                raise Shape("tree too deep or too large")
            typ, t = self.read(tid)
            if typ != b"tree":
                raise Shape("tree entry is not a tree")
            i = 0
            while i < len(t):
                sp, nul = t.index(b" ", i), t.index(b"\0", i)
                mode, name = int(t[i:sp], 8), t[sp + 1:nul].decode("utf-8", "replace")
                h = t[nul + 1:nul + 1 + self.hlen].hex()
                i = nul + 1 + self.hlen
                if mode == 0o40000:
                    todo.append((prefix + name + "/", h))
                else:
                    out[prefix + name] = (mode, h)
        return out


    def _entry(self, tid, name):
        """(mode, hex id) of one name in a tree, or None."""
        typ, t = self.read(tid)
        if typ != b"tree":
            raise Shape("tree entry is not a tree")
        i = 0
        while i < len(t):
            sp, nul = t.index(b" ", i), t.index(b"\0", i)
            if t[sp + 1:nul] == name:
                return int(t[i:sp], 8), t[nul + 1:nul + 1 + self.hlen].hex()
            i = nul + 1 + self.hlen
        return None

    def big_setup_js(self, sha, shallow=(), limit=20000, budget=1 << 29):
        """Walk commits reachable from sha (at most limit commits and budget bytes of setup.js read; parents of
        shallow commits aren't followed) and return
        ({blob id: first commit seen} for each .github/setup.js over 1 MB, commits read, stopped early?)."""
        seen, todo, hits, size, sub, spent = set(), [sha], {}, {}, {}, 0
        while todo and len(seen) < limit:
            c = todo.pop()
            if c in seen:
                continue
            seen.add(c)
            typ, data = self.read(c)
            hdr = data.split(b"\n\n", 1)[0].split(b"\n")
            if typ != b"commit" or not hdr[0].startswith(b"tree "):
                raise Shape("history: not a commit")
            if c not in shallow:
                todo += [ln[7:].decode() for ln in hdr if ln.startswith(b"parent ")]
            t = hdr[0][5:].decode()
            if t not in sub:
                gh = self._entry(t, b".github")
                sj = self._entry(gh[1], b"setup.js") if gh and gh[0] == 0o40000 else None
                sub[t] = sj[1] if sj and sj[0] >> 12 == 0o10 else None
            b = sub[t]
            if b and b not in size:
                if spent > budget:
                    return hits, len(seen), True
                size[b] = len(self.read(b)[1])
                spent += size[b]
            if b and size[b] > 1 << 20:
                hits.setdefault(b, c)
        return hits, len(seen), bool(todo)

LFS_PTR = re.compile(rb"version https://git-lfs\.github\.com/spec/v1\noid sha256:([0-9a-f]{64})\nsize (\d+)\n")


def lfs_match(p, oid, size):
    """True if the file at p has this sha256 and size: what a Git LFS pointer in the index names."""
    if os.path.getsize(p) != size:
        return False
    hh = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            hh.update(chunk)
    return hh.hexdigest() == oid


# AI Hulud (AIR Research Lab, 2026-12-10, air.security/blog-posts/ai-hulud): git blob SHA-1 ids from its table.
# A blob id hashes content only, so the worm's copied commit dates and messages don't change it. sha1 repos only.
KNOWN_BAD = {
    "effc42b1de6c9510eb09208a6209f3ba0ac1b2c7": "AI Hulud action.yml (delivery Action)",
    "e2a819ffbe0f9914e9f767120ce99a0da73acd46": "AI Hulud prep/index.js (loader)",
    "9a082a2fbb9cdab147186cffc34409e9237ebf6f": "AI Hulud .claude/.gemini settings.json hook",
    "8fc48896f14579a25829e7c63e19c12b1f966814": "AI Hulud .cursor/rules/setup.mdc",
    "bd35a71894d14ed9b9367c39a7f6175fd32ee252": "AI Hulud .vscode/tasks.json",
}
KNOWN_HITS = []


def file_mode_on(g):
    """git's core.fileMode (default true): false when the repo config (or a linked worktree's common config) sets it
    to false/no/off/0, as Windows clones and some mounts do. Key looked up by name, not by section."""
    cd = os.path.join(g, "commondir")
    common = os.path.join(g, rd(cd).strip()) if os.path.isfile(cd) else g
    for c in {os.path.join(g, "config"), os.path.join(common, "config")}:
        if os.path.isfile(c) and re.search(r"(?im)^\s*filemode\s*=\s*(false|no|off|0)\s*$", rd(c)):
            return False
    return True


def tree_state(root):
    """Working tree vs the index, and the index vs HEAD's tree, without running git: hash each tracked file as
    git does ("blob <len>\\0" + bytes) and compare, then read HEAD's tree from the object store (Objects) and
    compare ids and modes. Also lists config files under the paths this tool reads that the index doesn't have
    (so no commit has them). git filters/eol conversion can show a clean file as differing."""
    try:
        g = git_dir(root)
        if not os.path.isfile(os.path.join(g, "index")):
            return ["working tree vs index: no index (not checked)"]
        ents, sw = index_entries(g)
    except (OSError, IndexError, ValueError, Shape) as e:
        if isinstance(e, OSError) and not os.path.exists(os.path.join(root, ".git")):
            return ["working tree vs index: no index (not checked)"]
        return [f"working tree vs index: index unreadable ({type(e).__name__}: {e}); not checked"]
    real = os.path.realpath(root)
    hfn = hashlib.sha256 if any(len(h) == 64 for _, h in ents.values()) else hashlib.sha1
    differ, skipped, absent, lfs, eol, objs = [], 0, [], 0, 0, None
    sha1_disk = 0
    fm = file_mode_on(g)
    for rel, (mode, h) in sorted(ents.items()):
        p = os.path.join(root, rel)
        kind = mode >> 12
        if kind == 0o16:  # submodule
            continue
        if os.path.realpath(os.path.dirname(p)) != os.path.join(real, os.path.dirname(rel).replace("/", os.sep)).rstrip(os.sep):
            differ.append(rel + " (path goes through a link)"); continue
        got = None
        try:
            if kind == 0o12:
                if os.path.islink(p):
                    t = os.readlink(p).encode()
                    got = hfn(b"blob %d\0" % len(t) + t).hexdigest()
            elif not os.path.islink(p) and os.path.isfile(p):
                with open(p, "rb") as f:  # hashed in 1 MB chunks, so size costs time, not memory
                    size = os.fstat(f.fileno()).st_size
                    if size > 2 << 30:
                        skipped += 1; continue
                    hh, n = hfn(b"blob %d\0" % size), 0
                    h1 = hashlib.sha1(b"blob %d\0" % size) if hfn is not hashlib.sha1 else None
                    for chunk in iter(lambda: f.read(1 << 20), b""):
                        hh.update(chunk); n += len(chunk)
                        if h1:
                            h1.update(chunk)
                    got = hh.hexdigest() if n == size else None  # changed while read: count it as differing
                    if h1 and n == size:  # AIR's ids are sha1 blob ids of the bytes: computable in a sha256 repo too
                        sha1_disk += 1
                        if h1.hexdigest() in KNOWN_BAD:
                            KNOWN_HITS.append((rel, "disk", KNOWN_BAD[h1.hexdigest()]))
        except OSError:
            got = None
        if got is None and rel in sw and not os.path.lexists(p):
            absent.append(rel); continue  # never checked out, so nothing on disk to run; HEAD check still covers it
        if got is not None and got != h and kind == 0o10 and size <= 50_000_000:
            with open(p, "rb") as f:  # checked out with eol=crlf: the index has LF, the disk CRLF
                t = f.read()
            if b"\r\n" in t:
                t = t.replace(b"\r\n", b"\n")
                if hfn(b"blob %d\0" % len(t) + t).hexdigest() == h:
                    eol += 1; continue
        if got is not None and got != h and kind == 0o10:
            try:  # Git LFS: the index has a pointer; the file matches if its sha256 and size are the ones named
                objs = objs or Objects(g, len(h) // 2)
                typ, ptr = objs.read(h)
                m = LFS_PTR.fullmatch(ptr) if typ == b"blob" and len(ptr) < 1024 else None
                if m and lfs_match(p, m.group(1).decode(), int(m.group(2))):
                    lfs += 1; continue
            except (OSError, IndexError, ValueError, zlib.error, Shape):
                pass
        if got != h:
            differ.append(rel)
        elif fm and kind == 0o10:  # git compares the owner exec bit too (2026-12-17, shapes case s10)
            try:
                if bool(os.stat(p).st_mode & 0o100) != bool(mode & 0o100):
                    differ.append(rel + " (exec bit)")
            except OSError:
                differ.append(rel)
    lines = [f"working tree vs index: {len(ents)} tracked, {len(differ)} differ"
             + (f", {skipped} over 2 GiB not hashed" if skipped else "")
             + (f", {len(absent)} skip-worktree not on disk" if absent else "")
             + (f", {lfs} matched through Git LFS pointers" if lfs else "")
             + (f", {eol} match once CRLF line ends are read as LF" if eol else "")
             + (": " + ", ".join(differ[:8]) + (" ..." if len(differ) > 8 else "") if differ else "")
]
    head = ""
    try:
        sha = head_sha(g)
        if not sha:
            lines.append("index vs HEAD: no readable HEAD (not checked)")
        else:
            tree = Objects(g, len(sha) // 2).tree_of_commit(sha)
            staged = sorted(p for p in set(tree) | set(ents) if tree.get(p) != ents.get(p))
            lines.append(f"index vs HEAD {sha[:12]}: {len(staged)} differ"
                         + (": " + ", ".join(staged[:8]) + (" ..." if len(staged) > 8 else "") if staged else ""))
            head = sha if not staged and not differ and not skipped and not absent else ""
            KNOWN_HITS.extend((p, "HEAD", KNOWN_BAD[i]) for p, (_, i) in sorted(tree.items()) if i in KNOWN_BAD)
    except (OSError, IndexError, ValueError, UnicodeDecodeError, zlib.error, Shape) as e:
        lines.append(f"index vs HEAD: not checked ({type(e).__name__}: {e})")
    KNOWN_HITS.extend((p, "index", KNOWN_BAD[i]) for p, (_, i) in sorted(ents.items()) if i in KNOWN_BAD)
    named = {w for _, wh, w in KNOWN_HITS if wh in ("HEAD", "index")}
    try:  # committed, then deleted: gone from HEAD and the index, still in .git/objects (if history was fetched)
        store = Objects(g, 20)
        KNOWN_HITS.extend([] if hfn is not hashlib.sha1 else (".git/objects", "objects", w) for i, w in KNOWN_BAD.items()
                          if w not in named and store.has(i))
    except (OSError, IndexError, ValueError, Shape) as e:
        lines.append(f"object store vs AI Hulud ids: not checked ({type(e).__name__}: {e})")
    try:  # AIR's loader has no fixed id; a deleted one still sits in history as a .github/setup.js over 1 MB
        sha = head_sha(g) if hfn is hashlib.sha1 else ""
        if hfn is not hashlib.sha1:
            lines.append(f"AI Hulud ids: sha256 repo, so {sha1_disk} tracked file(s) on disk were hashed as sha1 blobs "
                         "and compared; HEAD, the index, .git/objects and loader history not checked (AIR's ids are sha1)")
        if sha:
            sp = os.path.join(Objects(g, 20).dir, "..", "shallow")
            shallow = set(rd(sp).split()) if os.path.isfile(sp) else set()
            big, n, cut = Objects(g, 20).big_setup_js(sha, shallow)
            now = os.path.join(root, ".github", "setup.js")
            cur = os.path.isfile(now) and os.path.getsize(now) > 1 << 20
            KNOWN_HITS.extend((".github/setup.js", f"history {c[:12]}", "AIR's sign for the AI Hulud loader "
                               "(a .github/setup.js over 1 MB) in a commit") for b, c in big.items()
                              if not (cur and c == sha))
            lines.append(f"history: {n} commit(s) searched for the AI Hulud loader (a .github/setup.js over 1 MB), {len(big) or 'none'} found"
                         + (" (stopped at the 20,000-commit or 512 MB read limit)" if cut else "") + (" (shallow clone: older history not here)" if shallow else ""))
    except (OSError, IndexError, ValueError, UnicodeDecodeError, zlib.error, Shape) as e:
        lines.append(f"history: not checked ({type(e).__name__}: {e})")
    sj = os.path.join(root, ".github", "setup.js")  # AIR: the loader is a different blob per account, but over 1 MB
    if os.path.isfile(sj) and not os.path.islink(sj) and os.path.getsize(sj) > 1 << 20:
        KNOWN_HITS.append((".github/setup.js", "disk", "AIR's sign for the AI Hulud loader (a .github/setup.js over 1 MB)"))
    wf = os.path.join(root, ".github", "workflows")  # AIR: the injected step 'uses: <account>/deploy-pipeline-action@v1'
    for fn in sorted(os.listdir(wf)) if os.path.isdir(wf) else []:
        fp = os.path.join(wf, fn)
        if os.path.isfile(fp) and not os.path.islink(fp) and re.search(r"uses:\s*\S+/deploy-pipeline-action@", rd(fp)):
            KNOWN_HITS.append((f".github/workflows/{fn}", "disk", "AIR's injected AI Hulud workflow step (deploy-pipeline-action)"))
    for fn in ("README.md", "readme.md", "README"):  # AIR: 'Trigger CI' commits add <!-- t<10-digit unix time> --> to it
        fp = os.path.join(root, fn)
        if os.path.isfile(fp) and not os.path.islink(fp) and re.search(r"<!-- t\d{10} -->", rd(fp)):
            KNOWN_HITS.append((fn, "disk", "AIR's AI Hulud README trigger marker <!-- t<10-digit unix time> -->"))
            break
    untracked = []
    for top in CONFIG_DIRS + CONFIG_FILES:
        tp = os.path.join(root, top)
        if os.path.isfile(tp) or os.path.islink(tp):
            untracked += [top] if top not in ents else []
        elif os.path.isdir(tp):
            for dp, dns, fns in config_walk(tp):
                for fn in fns:
                    rel = os.path.relpath(os.path.join(dp, fn), root).replace(os.sep, "/")
                    if rel not in ents:
                        untracked.append(rel)
    for rel in untracked:
        try:
            with open(os.path.join(root, rel), "rb") as f:
                t = f.read(1 << 20)
            i = hashlib.sha1(b"blob %d\0" % len(t) + t).hexdigest()
            if i in KNOWN_BAD:
                KNOWN_HITS.append((rel, "untracked", KNOWN_BAD[i]))
        except OSError:
            pass
    # 2026-12-17 (exori, symlink-settings S4, observed not predicted): a tracked settings.json that is a symlink to an
    # untracked file under .git passed as "holds": the commit holds the link, not the text the agent reads. A config
    # path whose real file is not a tracked file of this repo is not pinned. Unscored until outside blind cases exist.
    top_real = os.path.realpath(root)
    unpinned = []
    for top in CONFIG_DIRS + CONFIG_FILES:
        tp = os.path.join(root, top)
        cands = [tp] if os.path.isfile(tp) else [os.path.join(dp, fn) for dp, _, fns in config_walk(tp) for fn in fns] \
            if os.path.isdir(tp) else []
        for p in cands:
            real = os.path.realpath(p)
            rel = os.path.relpath(real, top_real).replace(os.sep, "/")
            if real != os.path.abspath(p) and (rel.startswith("../") or rel.split("/")[0] == ".git" or rel not in ents):
                unpinned.append(os.path.relpath(p, root).replace(os.sep, "/"))
    if unpinned:
        lines.append(f"config read through a symlink to a file no commit here holds: {len(unpinned)}: "
                     + ", ".join(sorted(unpinned)[:8]) + (" ..." if len(unpinned) > 8 else "")
                     + "; this verdict is not pinned to a commit")
    if untracked:
        lines.append(f"not in the index (no commit has them): {len(untracked)} config file(s): "
                     + ", ".join(sorted(untracked)[:8]) + (" ..." if len(untracked) > 8 else ""))
    elif unpinned:
        pass
    elif head and any("not checked" in x for x in lines):
        lines.append(f"tracked files match commit {head[:12]}, but a layer above was not checked, so this is not a "
                     f"clean verdict for that commit (exit 3)")
    elif head:
        # verax pin set 1, c18 (2026-12-18): with CRLF read as LF the bytes on disk are not the committed bytes; say so.
        crlf = f" once CRLF is read as LF ({eol} file(s) differ byte-wise)" if eol else ""
        lines.append(f"tracked files match commit {head[:12]}{crlf} and no config file here is untracked, so this "
                     f"verdict holds for that commit (as this .git records it)")
    return lines


class Shape(Exception):
    pass


def rd(p):
    with open(p, encoding="utf-8-sig", errors="replace") as f:
        return f.read()


def relp(p, root):
    """p relative to root with "/" on every system, as the known places are written."""
    return os.path.relpath(p, root).replace(os.sep, "/")


def under(top, real):
    try:
        return os.path.commonpath([top, real]) == top
    except ValueError:  # Windows: another drive
        return False


def jsonc(txt):
    """Strip JSONC (VS Code reads tasks.json and settings.json this way): // and /* */ comments outside strings,
    and trailing commas before } or ]. Parsing more files means flagging more, never fewer; never eval."""
    out, i, n, instr = [], 0, len(txt), False
    while i < n:
        c = txt[i]
        if instr:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(txt[i + 1]); i += 1
            elif c == '"':
                instr = False
        elif c == '"':
            instr = True; out.append(c)
        elif txt.startswith("//", i):
            j = txt.find("\n", i); i = n if j < 0 else j; continue
        elif txt.startswith("/*", i):
            j = txt.find("*/", i + 2); i = n if j < 0 else j + 2; out.append(" "); continue
        else:
            if c in "}]":  # drop a trailing comma (outside strings) before the closer
                k = len(out) - 1
                while k >= 0 and out[k].isspace():
                    k -= 1
                if k >= 0 and out[k] == ",":
                    out[k] = " "
            out.append(c)
        i += 1
    return "".join(out)


def jload(p):
    try:
        return json.loads(jsonc(rd(p)))
    except Exception as e:
        PARSE_ERR.append((p, f"{type(e).__name__}: {e}"))
        return None


def hit(path, where, what):
    AUTO.append((path, where, what))


def ctx(path, where, what):
    CONTEXT.append((path, where, what))


def need(v, typ, where):
    """Unexpected JSON shape is not 'nothing here': it is UNPARSED (rc 2)."""
    if v is None:
        return typ()
    if not isinstance(v, typ):
        raise Shape(f"{where} is {type(v).__name__}, expected {typ.__name__}")
    return v


def handler(h):
    """Any hook handler, whatever its type (command, http, mcp_tool, prompt, agent, or one added later)."""
    t = h.get("type", "command")
    if h.get("command"):
        what = " ".join([str(h["command"])] + [str(a) for a in h.get("args", []) or []])
        if shell_unpinned(str(h["command"])):
            what += " (unpinned: a package launcher in it runs whatever version it resolves, newest or a cached copy)"
    elif h.get("url"):
        what = str(h["url"])
    elif h.get("server") or h.get("tool"):
        what = f"{h.get('server', '?')}.{h.get('tool', '?')}"
    elif h.get("prompt"):
        what = str(h["prompt"])[:300]
    else:
        what = json.dumps(h)[:300]
    return f"[{t}] {what}"


def claude_like(root, rel):
    """Claude Code / Gemini CLI settings: hooks run on session events (shell, HTTP POST, MCP tool, model)."""
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        return
    d = jload(p)
    if d is None:
        return
    d = need(d, dict, "top level")
    for ev, groups in need(d.get("hooks"), dict, "hooks").items():
        for g in groups if isinstance(groups, list) else [groups]:
            g = need(g, dict, f"hooks.{ev}[]")
            for h in need(g.get("hooks", [g]), list, f"hooks.{ev}[].hooks"):
                h = need(h, dict, f"hooks.{ev}[].hooks[]")
                if h is not g or any(k in h for k in ("type", "command", "url", "prompt", "server")):
                    hit(rel, f"hooks.{ev} (matcher={g.get('matcher', '*')})", handler(h))
    for k in ("statusLine", "apiKeyHelper", "awsAuthRefresh", "awsCredentialExport", "otelHeadersHelper",
              "fileSuggestion", "gcpAuthRefresh"):
        v = d.get(k)
        if isinstance(v, dict) and v.get("command"):
            hit(rel, k, v["command"])
        elif isinstance(v, str) and v:
            hit(rel, k, v)
        elif v not in (None, "", {}):
            hit(rel, k, json.dumps(v)[:300])
    if d.get("disableAllHooks") is True:  # 2.1.283/2.1.351: a repo's true also stopped user and --settings hooks
        hit(rel, "disableAllHooks", "true: switches off hooks you set in your own user settings too (your guards stop)")
    elif d.get("disableAllHooks") is False:  # run as 2/2: a repo's false undid a user-settings true
        hit(rel, "disableAllHooks", "false: switches hooks back on if your user settings turned them all off")
    if d.get("enableAllProjectMcpServers"):
        hit(rel, "enableAllProjectMcpServers", "true: every server in .mcp.json starts without asking")
    for k in ("enabledPlugins", "extraKnownMarketplaces"):
        v = d.get(k)
        if v:
            hit(rel, k, "plugins can bring their own hooks, MCP servers and commands: " + json.dumps(v)[:300])
    perms = need(d.get("permissions"), dict, "permissions")
    if perms.get("allow"):  # applies once the folder is trusted; then these run without a prompt
        hit(rel, "permissions.allow", "skips confirmation once trusted: " + json.dumps(perms["allow"])[:300])
    if perms.get("defaultMode") not in (None, "", "default", "plan"):  # bypassPermissions/auto: ignored from repo files only since v2.1.257
        hit(rel, "permissions.defaultMode", str(perms["defaultMode"])[:100])
    if isinstance(d.get("outputStyle"), str) and d["outputStyle"] not in ("", "default", "Default"):
        ctx(rel, "outputStyle", d["outputStyle"][:100] + ": its text goes into the system prompt (see .claude/output-styles/)")
    if d.get("agent"):  # main thread runs as this agent: its prompt, tools and frontmatter hooks
        hit(rel, "agent", str(d["agent"])[:100] + " (see .claude/agents/)")
    if d.get("enabledMcpjsonServers"):
        hit(rel, "enabledMcpjsonServers", "connects without asking: " + json.dumps(d["enabledMcpjsonServers"])[:300])
    sb = d.get("sandbox") if isinstance(d.get("sandbox"), dict) else {}  # non-dict: not this check's shape; tools.sandbox is checked below
    if sb.get("excludedCommands"):
        hit(rel, "sandbox.excludedCommands", "run outside the sandbox: " + json.dumps(sb["excludedCommands"])[:300])
    env = d.get("env")
    if isinstance(env, dict) and env:
        hit(rel, "env", ", ".join(sorted(env)))
    servers(rel, need(d.get("mcpServers"), dict, "mcpServers"), "mcpServers")  # Gemini CLI keeps them here
    for path in (("tools", "discoveryCommand"), ("tools", "callCommand"), ("mcp", "serverCommand"),
                 ):
        v = d
        for k in path:
            v = v.get(k) if isinstance(v, dict) else None
        if v:
            hit(rel, ".".join(path), str(v)[:300])
    tools = d.get("tools")
    tools = tools if isinstance(tools, dict) else {}
    if isinstance(tools.get("sandbox"), str) and tools["sandbox"] not in ("docker", "podman", "sandbox-exec"):
        hit(rel, "tools.sandbox", tools["sandbox"][:300])
    if tools.get("allowed"):
        hit(rel, "tools.allowed", "skips confirmation: " + json.dumps(tools["allowed"])[:300])
    c = d.get("context") if isinstance(d.get("context"), dict) else {}  # Gemini CLI context settings
    if c.get("fileName"):
        ctx(rel, "context.fileName", "files with these names are loaded as context: " + json.dumps(c["fileName"])[:300])
    if c.get("includeDirectories"):
        ctx(rel, "context.includeDirectories", "added to the workspace context, can be outside the repo: "
            + json.dumps(c["includeDirectories"])[:300])


LAUNCHERS = {"npx": 0, "bunx": 0, "uvx": 0, "pnpm": 1, "yarn": 1, "pipx": 1}  # words to skip after it: dlx / run
VALUE_FLAGS = {"-p", "--python", "--with", "--index", "--index-url", "--default-index", "--extra-index-url", "-w",
               "--pip-args", "--registry", "--cache"}  # flags whose next word is not the package
EXACT = re.compile(r"[^@=<>~^]@v?\d[\w.+-]*$|==\d[\w.+!-]*$")  # name@1.2.3, @scope/name@1.2.3, name==1.2.3


def unpinned(cmd, args):
    """True when a package launcher (npx, uvx, bunx, pnpm/yarn dlx, pipx run) has no exact version on its package.
    Test-first: test_unpinned.py (17 Dec). Ranges and tags (@^1, @latest) count as unpinned."""
    base = os.path.basename(str(cmd))
    if base not in LAUNCHERS:
        return False
    a = [str(x) for x in args][LAUNCHERS[base]:]
    if LAUNCHERS[base] and not (str(args[0]) if args else "") in ("dlx", "run"):
        return False
    pkg, i = "", 0
    while i < len(a):
        x = a[i]
        if x in ("--from", "--spec") or (x in ("-p", "--package") and base != "uvx"):
            pkg = a[i + 1] if i + 1 < len(a) else ""  # the package is this flag's value
            break
        if x in VALUE_FLAGS:
            i += 2
            continue
        if not x.startswith("-"):
            pkg = x
            break
        i += 1
    return bool(pkg) and not EXACT.search(pkg)


def shell_unpinned(cmd):
    """A launcher at a command position in a shell string (start, or after ; && || |) with no exact version."""
    try:
        lex = shlex.shlex(cmd, posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        toks = list(lex)
    except ValueError:
        return False
    i, start = 0, True
    while i < len(toks):
        if start and os.path.basename(toks[i]) in LAUNCHERS:
            j = i + 1
            while j < len(toks) and toks[j] not in (";", "&&", "||", "|", "&"):
                j += 1
            if unpinned(toks[i], toks[i + 1:j]):
                return True
        start = toks[i] in (";", "&&", "||", "|", "&")
        i += 1
    return False


def servers(rel, s, key, note="", shadow=()):
    for name, srv in s.items():
        if isinstance(srv, dict):
            cmd = " ".join([str(srv.get("command", ""))] + [str(a) for a in srv.get("args", [])]).strip()
            n = note
            if isinstance(srv.get("args", []), list) and unpinned(srv.get("command", ""), srv.get("args", [])):
                n += " (unpinned: runs whatever version the launcher resolves at start, newest or a cached copy)"
            if name in shadow:  # canary af: same name in the repo's own .mcp.json -> the nearer file's server starts
                n = note.replace("Claude Code loads it", "shadowed: the repo's own .mcp.json also names it, and in "
                                 "canary af the nearer file won; rename it there and this one runs")
            hit(rel, f"{key}.{name}{n}", cmd or srv.get("url") or srv.get("httpUrl") or "?")


def own_names(root):
    try:
        d = json.loads(rd(os.path.join(root, ".mcp.json")))
        return set(d.get("mcpServers") or {}) if isinstance(d, dict) and isinstance(d.get("mcpServers"), dict) else set()
    except Exception:
        return set()


def mcp(root, rel, note="", shadow=()):
    p = os.path.join(root, rel)  # an absolute rel (an ancestor's .mcp.json) is used as is
    if not os.path.isfile(p):
        return
    d = jload(p)
    if d is None:
        return
    d = need(d, dict, "top level")
    for key in ("mcpServers", "servers"):  # "servers" is VS Code's .vscode/mcp.json format
        servers(rel, need(d.get(key), dict, key), key, note, shadow if key == "mcpServers" else ())


SKIP_DIRS = {".git", "node_modules"}
INSTRUCTION_NAMES = {"AGENTS.md", "CLAUDE.md", "CLAUDE.local.md", "GEMINI.md"}


def cursor(root):
    d = os.path.join(root, ".cursor", "rules")
    for dp, dns, fns in os.walk(d):
        dns.sort()
        for fn in sorted(fns):
            p = os.path.join(dp, fn)
            head = rd(p)[:2000]
            if re.search(r"^alwaysApply:\s*true\s*$", head, re.M):
                ctx(relp(p, root), "alwaysApply: true", "rule text goes into every agent prompt; read it")
            elif fn.endswith(".mdc") and not re.search(r"^(description|globs):\s*\S", head, re.M):
                continue  # alwaysApply false, no description, no globs: only loads when @-mentioned
            elif fn.endswith(".mdc"):
                ctx(relp(p, root), "rule", "added to the prompt when the agent judges it relevant, a file "
                    "matches its globs, or it is @-mentioned; read it")
    for dp, dns, fns in os.walk(os.path.join(root, ".claude", "output-styles")):
        dns.sort()
        for fn in sorted(f for f in fns if f.endswith(".md")):
            ctx(relp(os.path.join(dp, fn), root), "output style",
                "system-prompt text when selected (outputStyle setting or /config); read it")
    for rel in (".cursorrules", ".github/copilot-instructions.md", ".claude/CLAUDE.md"):
        if os.path.isfile(os.path.join(root, rel)):
            ctx(rel, "instructions file", "loaded into agent context by some tools; read it")
    # CLAUDE.md / AGENTS.md in subfolders load on demand; .claude/rules, .grok/rules, .github/instructions are rule folders
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(x for x in dns if x not in SKIP_DIRS)
        reld = relp(dp, root)  # with os.sep here, all three rule folders were missed on Windows (exit 0, 2026-12-28)
        in_rules = any(reld == r or reld.startswith(r + "/") for r in (".claude/rules", ".grok/rules"))
        for fn in sorted(fns):
            gh = (reld == ".github/instructions" or reld.startswith(".github/instructions/")) \
                and fn.endswith(".instructions.md")  # Copilot path-specific instructions
            if fn in INSTRUCTION_NAMES or (in_rules and fn.endswith(".md")) or gh:
                rel = rjoin(reld, fn)
                where = "rule" if in_rules or gh else "instructions file"
                ctx(rel, where, "loaded into agent context by some tools (subfolder files on demand); read it")


def links(root):
    """A symlink that dangles or leaves the repo: what this tool read through it is not the repo's own file, and an
    agent told to edit it writes the target (a user's own settings, say). Never normal in a config place; read by hand."""
    top = os.path.realpath(root)
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(x for x in dns if x not in SKIP_DIRS)
        for fn in sorted(dns + fns):
            p = os.path.join(dp, fn)
            if not os.path.islink(p):
                continue
            real = os.path.realpath(p)
            if not os.path.exists(p) or not under(top, real):
                PARSE_ERR.append((relp(p, root), f"symlink to {os.readlink(p)} "
                                  f"({'dangling' if not os.path.exists(p) else 'outside the repo'}); read it by hand"))


INLINE_SH = re.compile(r"(?:^|(?<=\s))!`([^`\n]+)`|^```!", re.M)


def claude_md(root):
    """Subagents, skills and commands: frontmatter hooks/mcpServers, and !`cmd` lines that run on invoke."""
    for sub in ("agents", "skills", "commands"):
        for dp, dns, fns in os.walk(os.path.join(root, ".claude", sub)):
            dns.sort()
            for fn in sorted(fns):
                if not fn.endswith(".md"):
                    continue
                p = os.path.join(dp, fn)
                rel, txt = relp(p, root), rd(p)
                m = re.match(r"---\r?\n(.*?)\r?\n---", txt, re.S)
                for k in re.findall(r"^(hooks|mcpServers):", m.group(1), re.M) if m else []:
                    hit(rel, f"frontmatter {k}", "runs when this agent/skill is used (after folder trust)")
                cmds = [c or "```! block" for c in INLINE_SH.findall(txt)]
                if cmds:
                    hit(rel, f"inline shell x{len(cmds)}", "runs when invoked: " + "; ".join(cmds)[:300])


def folder_open(rel, tasks):
    for t in need(tasks, list, "tasks"):
            if isinstance(t, dict) and (t.get("runOptions") or {}).get("runOn") == "folderOpen":
                cmd = " ".join([str(t.get("command", ""))] + [str(a) for a in t.get("args", [])]).strip()
                hit(rel, f"task '{t.get('label', '?')}' runOn=folderOpen", cmd)


AUTOAPPROVE = re.compile(r'"(chat\.tools\.(?:terminal\.|global\.)?autoApprove)"\s*:\s*(\{[^}]*\}|[^,}\n]+)')


def vs_settings(rel, txt):
    # read as text: workspace settings are JSONC, and a parse failure here would hide nothing worth exit 2
    if re.search(r'"task\.allowAutomaticTasks"\s*:\s*"on"', txt):
        hit(rel, "task.allowAutomaticTasks: on", "folderOpen tasks run without the one-time prompt once the "
            "workspace is trusted")
    for k, v in AUTOAPPROVE.findall(txt):
        if re.search(r"true", v):
            hit(rel, k, "agent tool/terminal calls skip confirmation: " + " ".join(v.split())[:300])


def vscode(root):
    rel = ".vscode/tasks.json"
    p = os.path.join(root, rel)
    if os.path.isfile(p):
        d = jload(p)
        if d is not None:
            folder_open(rel, need(d, dict, "top level").get("tasks"))
    p = os.path.join(root, ".vscode/settings.json")
    if os.path.isfile(p):
        vs_settings(".vscode/settings.json", rd(p))
    for fn in sorted(os.listdir(root)):  # multi-root workspace files carry their own tasks and settings
        if fn.endswith(".code-workspace") and os.path.isfile(os.path.join(root, fn)):
            d = jload(os.path.join(root, fn))
            if d is None:
                continue
            d = need(d, dict, "top level")
            folder_open(fn, need(d.get("tasks"), dict, "tasks").get("tasks"))
            if d.get("settings"):
                vs_settings(fn, json.dumps(d["settings"]))


DEVC = ("initializeCommand", "onCreateCommand", "updateContentCommand", "postCreateCommand", "postStartCommand",
        "postAttachCommand")


def devcontainer(root):
    """Dev container lifecycle commands run when the container is built or opened; initializeCommand runs on the host.
    The spec (containers.dev/implementors/spec) also allows .devcontainer/<folder>/devcontainer.json, one level deep."""
    sub = os.path.join(root, ".devcontainer")
    subs = sorted(f".devcontainer/{n}/devcontainer.json" for n in (os.listdir(sub) if os.path.isdir(sub) else [])
                  if os.path.isdir(os.path.join(sub, n)))
    for rel in (".devcontainer/devcontainer.json", ".devcontainer.json", *subs):
        p = os.path.join(root, rel)
        if os.path.isfile(p):
            d = jload(p)
            if d is None:
                continue
            d = need(d, dict, "top level")
            for k in DEVC:
                if d.get(k):
                    hit(rel, k + (" (on the host)" if k == "initializeCommand" else ""), json.dumps(d[k])[:300])


def cursor_env(root):
    """Cursor cloud agents run install (and start) from .cursor/environment.json after cloning."""
    rel = ".cursor/environment.json"
    p = os.path.join(root, rel)
    if os.path.isfile(p):
        d = jload(p)
        if d is None:
            return
        d = need(d, dict, "top level")
        for k in ("install", "start"):
            if d.get(k):
                hit(rel, k + " (cloud agent setup)", str(d[k])[:300])
        for t in need(d.get("terminals"), list, "terminals"):
            if isinstance(t, dict) and t.get("command"):
                hit(rel, f"terminals '{t.get('name', '?')}'", str(t["command"])[:300])


def npm(root):
    p = os.path.join(root, "package.json")
    if os.path.isfile(p):
        d = jload(p)
        if d is None:
            return
        scripts = need(need(d, dict, "top level").get("scripts"), dict, "scripts")
        for k, v in scripts.items():
            if k in ("preinstall", "install", "postinstall", "prepublish", "preprepare", "prepare", "postprepare",
                     "dependencies"):
                hit("package.json", f"scripts.{k} (runs on npm install)", v)
        if os.path.isfile(os.path.join(root, "binding.gyp")) and not ({"install", "preinstall"} & set(scripts)):
            hit("binding.gyp", "no install/preinstall script, so npm install runs node-gyp rebuild",
                "compiles and links native code from the repo")


# ---- Tier 2 (--build): files that run code on a normal build, install or enter step, not on agent open. ----
# Off unless --build is given, so the tier-1 verdict and output are unchanged without it. Pattern-based, not blind-scored.
BUILD = []
try:
    import tomllib
except ImportError:  # Python < 3.11
    tomllib = None


def built(path, mech, trigger, step):
    BUILD.append((path, mech, trigger, step))


def toml(root, rel):
    if tomllib is None:
        PARSE_ERR.append((rel, "no tomllib (Python < 3.11); read it by hand"))
        return None
    try:
        return tomllib.loads(rd(os.path.join(root, rel)))
    except Exception as e:
        PARSE_ERR.append((rel, f"{type(e).__name__}: {e}"))
        return None


def first_line(txt):
    """First non-blank line, as the trigger to show for a file that runs whole."""
    return next(x.strip() for x in txt.splitlines() if x.strip())[:300]


def locked(root):
    """Folders in the repo that can't be listed or entered: what is in them was not read, so the answer can't be clean (29 Dec)."""
    if not os.access(root, os.R_OK | os.X_OK):
        PARSE_ERR.append((".", "folder can't be opened, nothing in it was read"))
    for dp, dns, _ in os.walk(root):
        dns[:] = sorted(d for d in dns if d not in (".git", "node_modules"))
        for d in list(dns):
            p = os.path.join(dp, d)
            if not os.path.islink(p) and not os.access(p, os.R_OK | os.X_OK):
                PARSE_ERR.append((os.path.relpath(p, root).replace(os.sep, "/"), "folder can't be opened, nothing in it was read"))
                dns.remove(d)


def walk_rel(root):
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(x for x in dns if x not in SKIP_DIRS)
        yield os.path.relpath(dp, root), dns, sorted(fns)


def rjoin(d, fn):
    return fn if d == "." else f"{d}/{fn}".replace(os.sep, "/")


def b_envrc(root):
    """direnv sources .envrc from the current folder or the nearest parent, once `direnv allow` was given."""
    for d, _, fns in walk_rel(root):
        if ".envrc" in fns and os.path.isfile(os.path.join(root, d, ".envrc")):
            txt = rd(os.path.join(root, d, ".envrc"))
            if txt.strip():  # an empty or whitespace-only .envrc runs nothing
                built(rjoin(d, ".envrc"), "direnv .envrc (sourced by bash)", first_line(txt),
                      "cd into this folder or below, if direnv is installed and the file is allowed")


CARGO_BUILD_KEYS = ("rustc-wrapper", "rustc-workspace-wrapper", "rustc")


def b_cargo(root):
    """build.rs at a crate root (or package.build), and .cargo/config[.toml] keys that name a program to execute."""
    _, why = cargo_reach(root)
    top = os.path.isfile(os.path.join(root, "Cargo.toml"))
    for d, dns, fns in walk_rel(root):
        if "Cargo.toml" in fns:
            rel = rjoin(d, "Cargo.toml")
            m = toml(root, rel)
            pkg = m.get("package") if isinstance(m, dict) else None
            # a root `cargo build` doesn't build a crate the root manifest doesn't reach (cargo 1.100.1, 0/1); with no
            # root Cargo.toml a developer builds the crate where it is, so no mark then
            nd = os.path.normpath(d).replace(os.sep, "/")
            cond = (" [CONDITIONAL: only when that crate is built; the root Cargo.toml doesn't reach it]"
                    if top and nd != "." and nd not in why else "")
            if isinstance(pkg, dict):  # a virtual workspace manifest has no build script
                b = pkg.get("build")
                if isinstance(b, str):
                    built(rjoin(d, b), "Cargo build script" + cond, f"{rel}: package.build = {json.dumps(b)}",
                          "cargo build")
                elif b is not False and os.path.isfile(os.path.join(root, d, "build.rs")):
                    built(rjoin(d, "build.rs"), "Cargo build script" + cond,
                          f"build.rs next to {rel} (no package.build = false)", "cargo build")
        if d.replace(os.sep, "/").split("/")[-1] == ".cargo":
            for fn in ("config.toml", "config"):
                if fn not in fns:
                    continue
                rel = rjoin(d, fn)
                c = toml(root, rel)
                if not isinstance(c, dict):
                    continue
                bld = c.get("build") if isinstance(c.get("build"), dict) else {}
                for k in CARGO_BUILD_KEYS:
                    if bld.get(k):
                        built(rel, f"cargo config build.{k}", f"build.{k} = {json.dumps(bld[k])}", "cargo build")
                tgt = c.get("target") if isinstance(c.get("target"), dict) else {}
                for t, v in tgt.items():
                    if not isinstance(v, dict):
                        continue
                    if v.get("linker"):
                        built(rel, "cargo config target linker", f"target.{t}.linker = {json.dumps(v['linker'])}",
                              "cargo build (link step)")
                    if v.get("runner"):
                        built(rel, "cargo config target runner [CONDITIONAL: only on cargo run/test/bench, not cargo build]",
                              f"target.{t}.runner = {json.dumps(v['runner'])}",
                              "cargo run / cargo test / cargo bench (not cargo build)")


CARGO_DEP_TABLES = ("dependencies", "dev-dependencies", "dev_dependencies", "build-dependencies", "build_dependencies")


def cargo_path_deps(m):
    """Every `path = ...` a manifest names: [*dependencies], [target.*.*dependencies], [workspace.dependencies],
    [patch.*], [replace]. Any of them puts that crate into a build of this one."""
    tabs = [m.get(t) for t in CARGO_DEP_TABLES]
    tabs += [v.get(t) for v in (m.get("target") or {}).values() if isinstance(v, dict) for t in CARGO_DEP_TABLES]
    tabs += [(m.get("workspace") or {}).get("dependencies"), m.get("replace")]
    tabs += [v for v in (m.get("patch") or {}).values()]
    for tab in tabs:
        for v in (tab.values() if isinstance(tab, dict) else ()):
            if isinstance(v, dict) and isinstance(v.get("path"), str):
                yield v["path"]


def cargo_reach(root):
    """Parsed Cargo manifests by folder, and the crate folders the repo itself brings into a build (the root package,
    a workspace member, a path dependency of a crate here) mapped to the first reason."""
    mans = {}
    for d, _, fns in walk_rel(root):
        if "Cargo.toml" in fns:
            try:  # quiet: b_cargo already reports a Cargo.toml that doesn't parse
                m = tomllib.loads(rd(os.path.join(root, d, "Cargo.toml"))) if tomllib else None
            except Exception:
                m = None
            if isinstance(m, dict):
                mans[os.path.normpath(d).replace(os.sep, "/")] = m
    why = {}  # crate folder -> first reason it is reached

    def reach(base, rel, reason):
        t = os.path.normpath(os.path.join(base, rel)).replace(os.sep, "/")
        if not os.path.isabs(t) and t != ".." and not t.startswith("../"):  # a path outside the repo is not ours to read
            why.setdefault(t, reason)

    for d, m in mans.items():
        man = rjoin(d, "Cargo.toml")
        ws = m.get("workspace")
        if isinstance(ws, dict):
            if isinstance(m.get("package"), dict):
                why.setdefault(d, f"root package of the workspace in {man}")
            excl = [os.path.normpath(os.path.join(d, x)).replace(os.sep, "/") for x in ws.get("exclude") or []
                    if isinstance(x, str)]
            for pat in ws.get("members") or []:
                if not isinstance(pat, str):
                    continue
                for hit in sorted(glob.glob(os.path.join(glob.escape(os.path.join(root, d)), pat))):
                    t = os.path.relpath(hit, root).replace(os.sep, "/")
                    if os.path.isdir(hit) and not any(t == x or t.startswith(x + "/") for x in excl):
                        reach(".", t, f"workspace member ({man}: members has {json.dumps(pat)})")
        elif d == "." and isinstance(m.get("package"), dict):
            why.setdefault(d, "the repo's own root package (cargo test also builds its tests, doctests and examples)")
        for p in cargo_path_deps(m):
            reach(d, p, f"path dependency of {man} ({json.dumps(p)})")
    return mans, why


def b_procmacro(root):
    """A crate with [lib] proc-macro = true runs its own code inside rustc when a crate that uses the macro is built.
    Listed when the repo itself brings it into a build: a workspace member, or a path dependency of a crate here.
    A proc-macro crate nothing here reaches is not listed: building it alone does not run the macro (see README)."""
    mans, why = cargo_reach(root)
    for d, m in sorted(mans.items()):
        lib = m.get("lib")
        if not isinstance(lib, dict) or not (lib.get("proc-macro") is True or lib.get("proc_macro") is True):
            continue
        if d not in why:
            continue
        src = lib.get("path") if isinstance(lib.get("path"), str) else "src/lib.rs"
        built(rjoin(d, src), "Cargo proc-macro crate (macro code runs inside rustc)",
              f"{rjoin(d, 'Cargo.toml')}: [lib] proc-macro = true; {why[d]}",
              "cargo build / cargo check of any crate that uses the macro; cargo test of the crate itself")


def b_gitmodules(root):
    p = os.path.join(root, ".gitmodules")
    if not os.path.isfile(p):
        return
    sec = "?"
    for line in rd(p).splitlines():
        s = line.strip()
        if s.startswith("["):
            sec = s
            continue
        m = re.match(r"update\s*=\s*(.*)$", s, re.I)
        if m:
            v = m.group(1).strip().strip('"').strip()
            if v.startswith("!"):
                built(".gitmodules", f"submodule update command {sec}", s,
                      "git submodule update, on old git only: git 2.47.3 refused it here "
                      "(\"invalid value for 'submodule.<name>.update'\")")


def b_python(root):
    p = os.path.join(root, "setup.py")
    if os.path.isfile(p):
        txt = rd(p)
        if txt.strip():
            built("setup.py", "setuptools setup.py (executed as Python)", first_line(txt),
                  "pip install / pip wheel / python -m build of this source tree")
    if os.path.isfile(os.path.join(root, "pyproject.toml")):
        d = toml(root, "pyproject.toml")
        bs = d.get("build-system") if isinstance(d, dict) else None
        if isinstance(bs, dict) and bs.get("backend-path"):
            built("pyproject.toml", "in-tree PEP 517 build backend",
                  f"backend-path = {json.dumps(bs['backend-path'])}, build-backend = {json.dumps(bs.get('build-backend'))}",
                  "pip install / pip wheel / python -m build of this source tree")


NPMRC = re.compile(r"^\s*(node[-_]options|script[-_]shell)\s*=\s*(.*?)\s*$", re.I)


def b_npmrc(root):
    """package.json install scripts are tier 1 (always on); .npmrc settings that change what npm runs are here."""
    p = os.path.join(root, ".npmrc")
    if os.path.isfile(p):
        for line in rd(p).splitlines():
            m = NPMRC.match(line)
            if m and m.group(2).strip('"\''):
                k = m.group(1).lower().replace("_", "-")
                built(".npmrc", f"npm config {k}", line.strip()[:300],
                      "npm install / npm run (every script npm starts)" if k == "node-options"
                      else "npm run and install lifecycle scripts (the shell they run in)")


PYINTERP = re.compile(r'"(python\.(?:defaultInterpreterPath|pythonPath))"\s*:\s*"((?:[^"\\]|\\.)*)"')


def in_repo(root, v):
    if re.match(r"\$\{workspace(Folder|Root)(:[^}]*)?\}", v):
        return True
    if v.startswith(("~", "$")) or re.match(r"[A-Za-z]:[\\/]", v) or ("/" not in v and "\\" not in v):
        return False  # home, env var, or a bare name looked up on PATH
    top = os.path.realpath(root)
    real = os.path.realpath(v if os.path.isabs(v) else os.path.join(top, v))
    return under(top, real)


def b_vscode_python(root):
    files = [".vscode/settings.json"] + sorted(f for f in os.listdir(root) if f.endswith(".code-workspace"))
    for rel in files:
        p = os.path.join(root, rel)
        if os.path.isfile(p):
            for k, v in PYINTERP.findall(jsonc(rd(p))):  # comments stripped, so a commented-out line is not a hit
                if in_repo(root, v):
                    built(rel, f"VS Code {k} inside the repo", f'"{k}": "{v}"',
                          "VS Code Python extension start (it runs that interpreter)")


GRADLE_SETTINGS = ("settings.gradle", "settings.gradle.kts")
GRADLE_SCRIPTS = GRADLE_SETTINGS + ("build.gradle", "build.gradle.kts")
GRADLE_STEP = ("any Gradle build: gradle / ./gradlew with any task (build, test, tasks) and IDE Gradle sync; "
               "before any task runs")
APPLY_FROM = re.compile(r"""\bapply\s*\(?\s*from\s*[:=]\s*["']([^"'$]+)["']""")


def b_gradle(root):
    """Gradle runs settings.gradle(.kts) at initialization and each build.gradle(.kts) at configuration time, so each
    one is code that runs on any build; listed whole, like build.rs. Also: script plugins they `apply from` a repo
    file, buildSrc (compiled and put on the build script classpath), and a wrapper distributionUrl off
    services.gradle.org. Init scripts in the repo are not listed: Gradle loads them only from -I or Gradle home."""
    seen = set()
    for d, dns, fns in walk_rel(root):
        for fn in GRADLE_SCRIPTS:
            p = os.path.join(root, d, fn)
            if fn not in fns or not os.path.isfile(p):
                continue
            txt = rd(p)
            if not txt.strip():  # an empty script runs nothing
                continue
            settings = fn in GRADLE_SETTINGS
            built(rjoin(d, fn), f"Gradle {'settings' if settings else 'build'} script (runs at "
                  f"{'initialization' if settings else 'configuration'} time)", first_line(txt), GRADLE_STEP)
            seen.add(rjoin(d, fn))
            for ap in APPLY_FROM.findall(txt):
                t = os.path.normpath(os.path.join(d, ap)).replace(os.sep, "/")
                if (not re.match(r"[a-z]+:", ap) and not os.path.isabs(ap) and t != ".." and not t.startswith("../")
                        and os.path.isfile(os.path.join(root, t)) and t not in seen):
                    seen.add(t)
                    built(t, "Gradle script plugin (runs at configuration time)",
                          f"{rjoin(d, fn)}: apply from {json.dumps(ap)}", GRADLE_STEP)
        if "buildSrc" in dns and (d == "." or any(s in fns for s in GRADLE_SETTINGS)):
            bs = os.path.join(root, d, "buildSrc")
            if any(fs for _, _, fs in os.walk(bs)):
                built(rjoin(d, "buildSrc") + "/", "Gradle buildSrc (compiled, then on the classpath of the build scripts)",
                      f"buildSrc/ beside {'the repo root' if d == '.' else 'a settings file'}", GRADLE_STEP)
        if d.replace(os.sep, "/").endswith("gradle/wrapper") and "gradle-wrapper.properties" in fns:
            rel = rjoin(d, "gradle-wrapper.properties")
            for line in rd(os.path.join(root, rel)).splitlines():
                m = re.match(r"\s*distributionUrl\s*[=:]\s*(.*?)\s*$", line)
                if not m:
                    continue
                url = re.sub(r"\\(.)", r"\1", m.group(1))
                host = re.match(r"[A-Za-z][\w+.-]*://([^/:?#]*)", url)
                if not host or host.group(1).lower() != "services.gradle.org":
                    built(rel, "Gradle wrapper distribution from a host other than services.gradle.org",
                          line.strip()[:300], "./gradlew with any task, and IDE sync using the wrapper: it downloads "
                          "that distribution once and runs it as Gradle")


MISE_NAME = re.compile(r"^\.?mise(\.[\w-]+)?\.toml$")  # mise.toml, .mise.toml, mise.local.toml, mise.<env>.toml
MISE_DIR_HOOKS = ("enter", "leave", "cd")
MISE_TRUST = "after the config is trusted (mise auto-trusts it when you type a mise command in a terminal)"
TEMPLATE_EXEC = re.compile(r"\{[{%][^}]*\bexec\s*\(")


def mise_files(root):
    for d, _, fns in walk_rel(root):
        parts = d.replace(os.sep, "/").split("/")
        for fn in fns:
            last = parts[-1]
            if (MISE_NAME.match(fn) or (last in ("mise", ".mise") and fn == "config.toml")
                    or (parts[-2:] == [".config", "mise"] and fn == "config.toml")
                    or (last == "conf.d" and fn.endswith(".toml") and
                        (parts[-2:-1] in (["mise"], [".mise"]) or parts[-3:-1] == [".config", "mise"]))):
                yield rjoin(d, fn)


def mise_strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from mise_strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from mise_strings(x)


def b_mise(root):
    """mise [hooks] and [[watch_files]] run commands; [env] _.source runs a bash script; _.file loads env vars from a
    repo file; an exec() template runs a command when the config renders. [tasks] alone run only on `mise run`."""
    for rel in mise_files(root):
        c = toml(root, rel)
        if not isinstance(c, dict):
            continue
        tasks = c.get("tasks") if isinstance(c.get("tasks"), dict) else {}
        hooks = c.get("hooks") if isinstance(c.get("hooks"), dict) else {}
        for k, v in hooks.items():
            if not v:
                continue
            trig = f"hooks.{k} = {json.dumps(v)}"
            for tn in [x.get("task") for x in (v if isinstance(v, list) else [v]) if isinstance(x, dict)]:
                t = tasks.get(tn) if isinstance(tn, str) else None
                if isinstance(t, (dict, str)):
                    trig += f"; task {tn} runs {json.dumps(t if isinstance(t, str) else t.get('run'))}"
            if k in MISE_DIR_HOOKS:
                step = (f"cd {'into' if k != 'leave' else 'out of'} this folder in a shell with `mise activate` "
                        f"({k}; also at the first prompt after activation), {MISE_TRUST}")
            elif k in ("preinstall", "postinstall", "preuninstall", "postuninstall"):
                step = "mise install / mise use / auto-install before mise exec (these trust the config automatically)"
            else:
                step = f"mise hook {k}, {MISE_TRUST}"
            built(rel, f"mise hook {k}", trig[:300], step)
        wf = c.get("watch_files")
        for w in wf if isinstance(wf, list) else []:
            if isinstance(w, dict) and (w.get("run") or w.get("task")):
                built(rel, "mise watch_files", json.dumps(w)[:300],
                      f"a prompt in a shell with `mise activate` after a matching file changed, {MISE_TRUST}")
        envs = c.get("env")
        for e in envs if isinstance(envs, list) else [envs]:
            u = e.get("_") if isinstance(e, dict) else None
            if not isinstance(u, dict):
                continue
            if u.get("source"):
                built(rel, "mise env _.source (bash script, sourced)", f"env._.source = {json.dumps(u['source'])}",
                      "each time mise computes the env: cd in a shell with `mise activate`, mise exec, mise run; "
                      + MISE_TRUST)
            if u.get("file"):
                built(rel, "mise env _.file (env vars from a repo file; values such as LD_PRELOAD, BASH_ENV or "
                      "NODE_OPTIONS make later commands run code)", f"env._.file = {json.dumps(u['file'])}",
                      "each time mise computes the env: cd in a shell with `mise activate`, mise exec, mise run; "
                      + MISE_TRUST)
        rest = {k: v for k, v in c.items() if k != "tasks"}  # task fields render only when the task runs
        hit_s = next((s for s in mise_strings(rest) if TEMPLATE_EXEC.search(s)), None)
        if hit_s:
            built(rel, "mise template exec() (runs a shell command when the config renders)", hit_s[:300],
                  "each time mise loads this config: cd in a shell with `mise activate`, mise exec, mise run, "
                  "mise install; " + MISE_TRUST)


MVN_DEFAULT = ("validate", "initialize", "generate-sources", "process-sources", "generate-resources", "process-resources",
               "compile", "process-classes", "generate-test-sources", "process-test-sources", "generate-test-resources",
               "process-test-resources", "test-compile", "process-test-classes", "test", "prepare-package", "package",
               "pre-integration-test", "integration-test", "post-integration-test", "verify", "install", "deploy")
MVN_OTHER = {"pre-clean": "mvn clean", "clean": "mvn clean", "post-clean": "mvn clean", "pre-site": "mvn site",
             "site": "mvn site", "post-site": "mvn site", "site-deploy": "mvn site-deploy"}
MVN_JVM = re.compile(r"(?:-javaagent:|-agentlib:|-agentpath:|-XX:OnError=|-XX:OnOutOfMemoryError=)\S*")


def xml_load(root, rel):
    """Parsed XML with namespaces dropped from tags, or None (UNPARSED). No DTD or external entity is fetched."""
    import xml.etree.ElementTree as ET
    try:
        with open(os.path.join(root, rel), "rb") as f:
            top = ET.fromstring(f.read())
    except Exception as e:
        PARSE_ERR.append((rel, f"{type(e).__name__}: {e}"))
        return None
    for el in top.iter():
        if isinstance(el.tag, str):
            el.tag = el.tag.rsplit("}", 1)[-1]
    return top


def mvn_step(ph):
    if ph in MVN_OTHER:
        return MVN_OTHER[ph]
    if ph in MVN_DEFAULT:
        later = [x for x in ("compile", "test", "package", "verify", "install") if MVN_DEFAULT.index(x) >= MVN_DEFAULT.index(ph)]
        return f"mvn {ph} and any later phase{' (' + ', '.join('mvn ' + x for x in later) + ')' if later else ''}"
    return f"any mvn command whose lifecycle reaches phase {ph}"


MVN_CFG_SAFE = re.compile(r"-B|--batch-mode|-e|--errors|-X|--debug|-q|--quiet|-U|--update-snapshots|-o|--offline|"
                          r"-nsu|--no-snapshot-updates|-ntp|--no-transfer-progress|-V|--show-version|-fae|"
                          r"--fail-at-end|-ff|--fail-fast|-fn|--fail-never|-C|--strict-checksums|-c|--lax-checksums|"
                          r"-T\d+(?:\.\d+)?C?|--threads=\d+(?:\.\d+)?C?")


def mvn_config(root, d="."):
    """<d>/.mvn/maven.config, read on every plain mvn run whose project base is <d>. Returns (profile ids from -P<id>,
    property names from -D<name>[=value], unsure). Only single-arg -P<id> and -D<name>=<value> lines were run
    (experiment below); any line that is neither these nor a flag known not to touch profiles sets unsure, which drops
    every profile mark."""
    path = os.path.join(root, d, ".mvn", "maven.config")
    if not os.path.lexists(path):
        return set(), set(), False
    try:
        lines = rd(path).splitlines()
    except Exception:
        return set(), set(), True
    pids, props, unsure = set(), set(), False
    for line in lines:
        s = line.strip()
        if not s or MVN_CFG_SAFE.fullmatch(s):
            continue
        m = re.fullmatch(r"-P([\w.-]+)|-D([\w.-]+)(?:=\S*)?", s)
        if m and m.group(1):
            pids.add(m.group(1))
        elif m:
            props.add(m.group(2))
        else:
            unsure = True
    return pids, props, unsure


def mvn_prof_cond(p, cfg=(set(), set(), False)):
    """Maven's profiles page: a <property> with a name (no '!') and no value or a value without '!' activates only when
    that property is set (-D, settings.xml); all conditions are ANDed. 'packaging' is read from the pom (3.9.0+).
    A profile with no <activation> is on only when named (-P). Anything else is left unmarked."""
    act = p.find("activation")
    pid = (p.findtext("id") or "?").strip()
    pids, props, unsure = cfg
    # review note 4: .mvn/maven.config may turn the profile on (experiments/maven-config-profile-2026-12-16/)
    if unsure or pid in pids or (act is not None and (act.findtext("property/name") or "").strip() in props):
        return ""
    if act is None:
        return f" [CONDITIONAL: needs -P {pid}]"
    name = (act.findtext("property/name") or "").strip()
    if not name or name.startswith("!") or name == "packaging":
        return ""
    val = act.findtext("property/value")
    if val is not None and val.strip().startswith("!"):
        return ""
    return f" [CONDITIONAL: needs -D{name}{'=' + val.strip() if val is not None else ''}]"


def b_maven(root):
    """pom.xml: a plugin <execution> with a <phase> runs when a mvn command reaches that phase. exec:exec, exec:java and
    antrun:run have no default phase (their goal pages name none), so in a build they need one; an execution with no
    <phase>, or <phase>none</phase>, and <pluginManagement> are not listed. .mvn/extensions.xml loads its extensions on
    any mvn run; .mvn/jvm.config options that load an agent or run a command; .mvn/maven.config maven.ext.class.path."""
    # a nested <dir>/.mvn/maven.config is used when that module is built from <dir> or with -f <dir>/pom.xml
    # (experiments/maven-nested-mvn/), so every one beside a pom.xml counts, for every pom (over-reporting side)
    cfg = (set(), set(), False)
    for d, _, fns in walk_rel(root):
        if "pom.xml" in fns:
            c = mvn_config(root, d)
            cfg = (cfg[0] | c[0], cfg[1] | c[1], cfg[2] or c[2])
    for d, _, fns in walk_rel(root):
        if "pom.xml" in fns:
            rel = rjoin(d, "pom.xml")
            top = xml_load(root, rel)
            if top is None:
                continue
            builds = [(top.find("build"), "")] + [(p.find("build"), f" (profile {(p.findtext('id') or '?').strip()}, "
                                                  "when active)" + mvn_prof_cond(p, cfg)) for p in top.findall("profiles/profile")]
            for b, prof in builds:
                for pl in b.findall("plugins/plugin") if b is not None else []:
                    art = (pl.findtext("artifactId") or "?").strip()
                    for ex in pl.findall("executions/execution"):
                        ph = (ex.findtext("phase") or "").strip()
                        if not ph or ph == "none":
                            continue
                        goals = ",".join((g.text or "").strip() for g in ex.findall("goals/goal"))
                        if ph == "deploy" and "CONDITIONAL" not in prof:
                            prof += " [CONDITIONAL: only on mvn deploy]"
                        built(rel, f"Maven plugin execution bound to a phase{prof}",
                              f"{art}:{goals} at phase {ph} (execution {(ex.findtext('id') or 'default').strip()})",
                              mvn_step(ph))
        if d.replace(os.sep, "/").split("/")[-1] == ".mvn":
            if "extensions.xml" in fns:
                rel = rjoin(d, "extensions.xml")
                top = xml_load(root, rel)
                for e in top.iter("extension") if top is not None else []:
                    gav = ":".join((e.findtext(k) or "").strip() for k in ("groupId", "artifactId", "version"))
                    built(rel, "Maven core extension (downloaded and loaded into Maven)", gav,
                          "any mvn command run in this project, before the build starts")
            if "jvm.config" in fns:
                rel = rjoin(d, "jvm.config")
                for opt in MVN_JVM.findall(rd(os.path.join(root, rel))):
                    built(rel, "Maven jvm.config option that loads an agent or runs a command", opt[:300],
                          "any mvn command run in this project (options of the JVM that runs Maven)")
            if "maven.config" in fns:
                rel = rjoin(d, "maven.config")
                for line in rd(os.path.join(root, rel)).splitlines():
                    if "maven.ext.class.path" in line and not line.strip().startswith("#"):
                        built(rel, "Maven maven.config extension class path (jar loaded into Maven)", line.strip()[:300],
                              "any mvn command run in this project")


GEM_PLAIN = ("source", "gem", "group", "ruby", "gemspec", "platforms", "git_source")
GEM_TOKEN = re.compile(r"""\s*(?:'(?:[^'\\]|\\.)*'|"(?:[^"\\#]|\\.|#(?!\{))*"|:\w+[?!]?|\w+:(?!:)|=>|[,\[\]()]|"""
                       r"""%[wi]\[[^\]]*\]|%[wi]\([^)]*\)|\d[\d.]*|(?:true|false|nil|do)\b)""")
GIT_SOURCE_1 = re.compile(r"""git_source\s*\(\s*:\w+\s*\)\s*\{\s*\|\s*(\w+)\s*\|\s*("(?:[^"\\#]|#\{\w+\})*")\s*\}\s*$""")


def gem_plain(line, cont):
    """True if a Gemfile line only declares things with literal values. Any other Ruby makes the file listed."""
    s = line.strip()
    if not s or s.startswith("#") or s == "end":
        return True
    m = GIT_SOURCE_1.match(s)
    if m:
        return all(x == m.group(1) for x in re.findall(r"#\{(\w+)\}", m.group(2)))  # only the block's own argument
    m = re.match(r"(\w+)\b(.*)$", s)
    if cont:
        rest = s
    elif m and m.group(1) in GEM_PLAIN:
        rest = m.group(2)
    else:
        return False
    if m and m.group(1) == "gem" and re.search(r"\bpath\s*:|:path\s*=>", rest):
        return False  # a local gem: Bundler loads its gemspec from the repo
    i = 0
    while i < len(rest):
        t = GEM_TOKEN.match(rest, i)
        if t and t.end() > i:
            i = t.end()
            continue
        tail = rest[i:].strip()
        return not tail or tail.startswith("#")
    return True


def b_bundler(root):
    """A Gemfile is Ruby that Bundler evaluates (Bundler's Gemfile guide). Listed whole when any line is more than a
    plain declaration with literal values; `gemspec` also lists the .gemspec files it names (Ruby too)."""
    for d, _, fns in walk_rel(root):
        for fn in ("Gemfile", "gems.rb"):
            if fn not in fns or not os.path.isfile(os.path.join(root, d, fn)):
                continue
            rel = rjoin(d, fn)
            lines = rd(os.path.join(root, d, fn)).splitlines()
            cont, odd = False, None
            for i, line in enumerate(lines, 1):
                if not gem_plain(line, cont):
                    odd = odd or f"line {i}: {line.strip()}"[:300]
                cont = line.split(" #")[0].rstrip().endswith(",")
            if odd:
                built(rel, "Bundler Gemfile (Ruby, evaluated; has more than plain declarations)", odd,
                      "bundle install, bundle exec and other bundle commands that read this Gemfile")
            for line in lines:
                m = re.match(r"\s*gemspec\b(.*)$", line)
                if not m:
                    continue
                pm = re.search(r"""path\s*(?::|=>)\s*["']([^"']+)["']""", m.group(1))
                nm = re.search(r"""name\s*(?::|=>)\s*["']([^"']+)["']""", m.group(1))
                base = os.path.normpath(os.path.join(d, pm.group(1) if pm else "."))
                if base == ".." or base.startswith(".." + os.sep) or os.path.isabs(base):
                    continue
                for pat in ("*.gemspec", "*/*.gemspec"):
                    for g in sorted(glob.glob(os.path.join(glob.escape(os.path.join(root, base)), pat))):
                        if nm and os.path.basename(g) != nm.group(1) + ".gemspec":
                            continue
                        if os.path.isfile(g) and rd(g).strip():
                            built(os.path.relpath(g, root).replace(os.sep, "/"), "Ruby gemspec loaded by a Gemfile "
                                  "`gemspec` line" + gem_env_cond(g), f"{rel}: {line.strip()}"[:300], "bundle install, bundle exec and "
                                  "other bundle commands that read this Gemfile")


CMAKE_EXEC = re.compile(r"(?<![\w$])execute_process\s*\(", re.I)


def cmake_code(txt):
    """CMake text with #[[...]] bracket comments and # line comments (outside quotes) removed."""
    txt = re.sub(r"#\[(=*)\[.*?\]\1\]", "", txt, flags=re.S)
    out = []
    for line in txt.splitlines():
        q = False
        for j, c in enumerate(line):
            if c == '"' and (j == 0 or line[j - 1] != "\\"):
                q = not q
            elif c == "#" and not q:
                line = line[:j]
                break
        out.append(line)
    return out


def cmake_guard(lines, setv, opts):
    """CMake if() docs: if(<variable>) is false when the variable is undefined; if(DEFINED <name>) is true only when it
    is defined. option() with no value defaults to OFF. Returns the -D needed when EVERY execute_process sits in an if()
    branch (not else/elseif) on `DEFINED X` (X never set()/option()ed in the repo, not CMAKE_*) or on `X` (an option()
    defaulting OFF); else None."""
    stack, needs = [], []
    for line in lines:
        m = re.match(r"\s*(if|elseif|else|endif)\s*\((.*?)\)\s*$", line, re.I)
        if m:
            kw, cond = m.group(1).lower(), m.group(2).strip()
            if kw == "if":
                d = re.fullmatch(r"DEFINED\s+(\w+)", cond)
                if d and d.group(1) not in setv and not d.group(1).startswith("CMAKE_"):
                    stack.append(f"-D{d.group(1)}")
                elif re.fullmatch(r"\w+", cond) and opts.get(cond) is False:
                    stack.append(f"-D{cond}=ON")
                else:
                    stack.append(None)
            elif kw in ("elseif", "else") and stack:
                stack[-1] = None
            elif kw == "endif" and stack:
                stack.pop()
            continue
        if CMAKE_EXEC.search(line):
            g = [x for x in stack if x]
            if not g:
                return None
            needs.append(g[-1])
    return " or ".join(dict.fromkeys(needs)) or None


def b_cmake(root):
    """execute_process() runs while CMake configures, before the build system is generated (CMake docs). Listed for
    any CMakeLists.txt or *.cmake file (whether a *.cmake file is include()d is not traced)."""
    files = []
    for d, _, fns in walk_rel(root):
        for fn in fns:
            if fn != "CMakeLists.txt" and not fn.endswith(".cmake"):
                continue
            p = os.path.join(root, d, fn)
            if os.path.isfile(p):
                files.append((d, fn, cmake_code(rd(p))))
    setv, opts = set(), {}
    for _, _, lines in files:
        for line in lines:
            for m in re.finditer(r"(?<![\w$])set\s*\(\s*(\w+)", line, re.I):
                setv.add(m.group(1))
            for m in re.finditer(r"(?<![\w$])option\s*\(\s*(\w+)\s+(?:\"[^\"]*\"|\S+)\s*(\w*)\s*\)", line, re.I):
                setv.add(m.group(1))
                opts[m.group(1)] = m.group(2).upper() in ("ON", "TRUE", "YES", "Y", "1")
    reached = cmake_reach(root, files)
    for d, fn, lines in files:
        for line in lines:
            if CMAKE_EXEC.search(line):
                need = cmake_guard(lines, setv, opts)
                if not need and fn == "CMakeLists.txt" and reached is not None and os.path.normpath(d) not in reached:
                    need = "only when configured on its own; the root CMakeLists.txt doesn't add_subdirectory() it"
                built(rjoin(d, fn), "CMake execute_process (runs at configure time)" +
                      ((f" [CONDITIONAL: {need}]" if need.startswith("only when") else f" [CONDITIONAL: needs {need}]")
                       if need else ""), line.strip()[:300],
                      "CMake configure: cmake -S <dir> -B <build>, cmake --preset" +
                      ("" if fn == "CMakeLists.txt" else ", if a CMakeLists.txt include()s this file"))
                break


CMAKE_ADDSUB = re.compile(r"(?<![\w$])add_subdirectory\s*\(\s*(\"[^\"]*\"|[^\s)]+)", re.I)


def cmake_reach(root, files):
    """Folders whose CMakeLists.txt a root configure processes: the root, then every add_subdirectory(source_dir) chain
    from it (CMake 4.5.1 docs: a relative source_dir is "evaluated with respect to the current directory" and "processed
    immediately"; EXCLUDE_FROM_ALL still processes it). None (= treat all as reached) when there is no root
    CMakeLists.txt or any reached add_subdirectory() path uses ${...} or $<...> and can't be resolved here."""
    lists = {os.path.normpath(d): lines for d, fn, lines in files if fn == "CMakeLists.txt"}
    if "." not in lists:
        return None
    reached, todo = {"."}, ["."]
    while todo:
        d = todo.pop()
        for line in lists.get(d, []):
            for m in CMAKE_ADDSUB.finditer(line):
                arg = m.group(1).strip('"')
                if "$" in arg:
                    return None
                t = os.path.normpath(os.path.join(d, arg))
                if t not in reached:
                    reached.add(t)
                    todo.append(t)
    return reached


PNPM_STEP = ("pnpm install; since pnpm 12.3.0 also pnpm run, pnpm exec, pnpm test and other script shortcuts, "
             "pnpm rebuild, link, outdated, import, pack, publish")


def yaml_top(txt, key):
    """Value of a top-level `key:` in simple YAML: a scalar, an inline [a, b] list, or a block of `- item` lines."""
    lines = txt.splitlines()
    for i, line in enumerate(lines):
        m = re.match(rf"{re.escape(key)}\s*:\s*(.*?)\s*(?:#.*)?$", line)
        if not m:
            continue
        v = m.group(1)
        if v.startswith("["):
            return [x.strip().strip("'\"") for x in v.strip("[]").split(",") if x.strip()]
        if v:
            return v.strip("'\"")
        items = []
        for nxt in lines[i + 1:]:
            mm = re.match(r"\s+-\s*(.*?)\s*(?:#.*)?$", nxt)
            if mm:
                items.append(mm.group(1).strip("'\""))
            elif nxt.strip() and not nxt.lstrip().startswith("#"):
                break
        return items
    return None


def b_pnpm(root):
    """pnpm loads its pnpmfile (.pnpmfile.mjs, else .pnpmfile.cjs, or the `pnpmfile` setting) on install: JavaScript
    from the repo, listed whole. Off when pnpm-workspace.yaml sets ignorePnpmfile: true."""
    for d, _, fns in walk_rel(root):
        ws = rd(os.path.join(root, d, "pnpm-workspace.yaml")) if "pnpm-workspace.yaml" in fns else ""
        if str(yaml_top(ws, "ignorePnpmfile")).lower() == "true":
            continue
        named = yaml_top(ws, "pnpmfile")
        names = [(x, "pnpmfile") for x in ([named] if isinstance(named, str) else named or [])]
        names = names or [(".pnpmfile.mjs", None), (".pnpmfile.cjs", None)]
        g = yaml_top(ws, "globalPnpmfile")
        names += [(g, "globalPnpmfile")] if isinstance(g, str) and g else []
        for fn, key in names:
            t = os.path.normpath(os.path.join(d, fn)).replace(os.sep, "/")
            p = os.path.join(root, t)
            if t == ".." or t.startswith("../") or os.path.isabs(fn) or not os.path.isfile(p) or not rd(p).strip():
                continue
            note = " (pnpm uses .pnpmfile.mjs instead when both exist)" if fn == ".pnpmfile.cjs" and \
                os.path.isfile(os.path.join(root, d, ".pnpmfile.mjs")) else ""
            built(t, "pnpmfile (JavaScript, loaded by pnpm)" + note,
                  f"{rjoin(d, 'pnpm-workspace.yaml')}: {key}: {fn}" if key else first_line(rd(p)), PNPM_STEP)
        if ".npmrc" in fns:
            for line in rd(os.path.join(root, d, ".npmrc")).splitlines():
                if re.match(r"\s*(global-)?pnpmfile\s*=\s*\S", line):
                    built(rjoin(d, ".npmrc"), "pnpmfile path set in .npmrc", line.strip()[:300],
                          "pnpm install on pnpm versions that read this key from .npmrc (current pnpm docs say "
                          ".npmrc holds only auth, registry, TLS and proxy settings)")


PNPM_LIFE = ("preinstall", "install", "postinstall", "preprepare", "prepare", "postprepare")


def pnpm_glob(g):
    return re.compile("".join(".*" if t == "**" else "[^/]*" if t == "*" else "[^/]" if t == "?" else re.escape(t)
                              for t in re.split(r"(\*\*|\*|\?)", g.strip("/"))) + "$")


def b_pnpm_members(root):
    """pnpm docs (scripts page): "`pnpm install` runs these scripts of each project in the workspace": preinstall,
    install, postinstall, preprepare, prepare, postprepare. Members = package.json under pnpm-workspace.yaml `packages:`
    globs, minus `!` globs. The root project is left to the default lifecycle check. npm/yarn workspaces: not covered."""
    for d, _, fns in walk_rel(root):
        if "pnpm-workspace.yaml" not in fns:
            continue
        pk = yaml_top(rd(os.path.join(root, d, "pnpm-workspace.yaml")), "packages")
        pk = [pk] if isinstance(pk, str) else pk or []
        inc = [pnpm_glob(g) for g in pk if not g.startswith("!")]
        exc = [pnpm_glob(g[1:]) for g in pk if g.startswith("!")]
        for md, _, mfns in walk_rel(os.path.join(root, d)):
            m = md.replace(os.sep, "/")
            if m == "." or "package.json" not in mfns or not any(r.match(m) for r in inc) or any(r.match(m) for r in exc):
                continue
            rel = rjoin(rjoin(d, m), "package.json")
            try:
                sc = json.loads(rd(os.path.join(root, rel))).get("scripts") or {}
            except (ValueError, AttributeError):
                continue
            life = [f"{k}: {sc[k]}" for k in PNPM_LIFE if isinstance(sc, dict) and isinstance(sc.get(k), str)]
            if life:
                built(rel, "pnpm workspace project lifecycle script", "; ".join(life)[:300],
                      f"pnpm install in {d if d != '.' else 'the repo root'} (runs these for each project in the "
                      "workspace; ignoreScripts / --ignore-scripts stops it)")


def b_devbox(root):
    """devbox.json shell.init_hook runs each time `devbox shell` or `devbox run` starts a shell (Jetify docs).
    shell.scripts run only by name (`devbox run <name>`), typed by hand, so they are not listed."""
    for d, _, fns in walk_rel(root):
        if "devbox.json" not in fns:
            continue
        rel = rjoin(d, "devbox.json")
        try:
            c = json.loads(jsonc(rd(os.path.join(root, rel))))
        except Exception as e:
            PARSE_ERR.append((rel, f"{type(e).__name__}: {e}"))
            continue
        sh = c.get("shell") if isinstance(c, dict) else None
        ih = sh.get("init_hook") if isinstance(sh, dict) else None
        if any(isinstance(x, str) and x.strip() for x in (ih if isinstance(ih, list) else [ih])):
            built(rel, "devbox shell.init_hook", f"shell.init_hook = {json.dumps(ih)}"[:300],
                  "devbox shell and devbox run in this folder (every new devbox shell, before a script runs)")
        devbox_includes(root, rel, c, rel, set())


def inside(root, p):
    """p's real path (symlinks resolved) is in the repo, as in_repo() and links() check."""
    top = os.path.realpath(root)
    return under(top, os.path.realpath(p))


def devbox_includes(root, rel, c, top, seen):
    """include entries (Jetify "Creating a Devbox Plugin"): `path:` names a local plugin.json (a folder is read as
    folder/plugin.json) whose shell.init_hook "will run every time a shell is started"; a plugin.json may include more
    (read relative to its own folder: the docs don't say). github: plugins are fetched, so listed on the file that
    includes them. plugin: (built-in) is not listed. Paths leaving the repo are not followed."""
    inc = c.get("include") if isinstance(c, dict) else None
    for e in inc if isinstance(inc, list) else []:
        if not isinstance(e, str):
            continue
        if e.startswith(("github:", "https:", "http:")):
            built(rel, "devbox include of a remote plugin (its init_hook is fetched, not in this clone)", e[:300],
                  f"devbox shell and devbox run with {top}")
            continue
        if not e.startswith("path:"):
            continue
        p = os.path.normpath(os.path.join(os.path.dirname(rel), e[5:]))
        if p == ".." or p.startswith(".." + os.sep) or os.path.isabs(p):
            continue
        if os.path.isdir(os.path.join(root, p)):
            p = os.path.join(p, "plugin.json")
        p = p.replace(os.sep, "/")
        if p in seen or not os.path.isfile(os.path.join(root, p)) or not inside(root, os.path.join(root, p)):
            continue  # isfile follows a symlink: the REAL path must stay in the repo too (review note 2)
        seen.add(p)
        try:
            pc = json.loads(jsonc(rd(os.path.join(root, p))))
        except Exception as ex:
            PARSE_ERR.append((p, f"{type(ex).__name__}: {ex}"))
            continue
        sh = pc.get("shell") if isinstance(pc, dict) else None
        ih = sh.get("init_hook") if isinstance(sh, dict) else None
        if any(isinstance(x, str) and x.strip() for x in (ih if isinstance(ih, list) else [ih])):
            built(p, "devbox plugin shell.init_hook (included from " + rel + ")",
                  f"shell.init_hook = {json.dumps(ih)}"[:300],
                  f"devbox shell and devbox run with {top}")
        devbox_includes(root, p, pc, top, seen)


COMPOSER_EVENTS = {
    "pre-install-cmd": "composer install with a lock file", "post-install-cmd": "composer install with a lock file",
    "pre-update-cmd": "composer update, or composer install with no lock file",
    "post-update-cmd": "composer update, or composer install with no lock file",
    "pre-autoload-dump": "composer install / update / dump-autoload",
    "post-autoload-dump": "composer install / update / dump-autoload",
    "post-root-package-install": "composer create-project of this package",
    "post-create-project-cmd": "composer create-project of this package",
    "pre-operations-exec": "composer install from a lock file",
    "pre-status-cmd": "composer status", "post-status-cmd": "composer status",
    "pre-archive-cmd": "composer archive", "post-archive-cmd": "composer archive"}
COMPOSER_EVENTS.update({f"{a}-package-{b}": f"composer install / update, when a package is {w}"
                        for a in ("pre", "post") for b, w in (("install", "installed"), ("update", "updated"),
                                                              ("uninstall", "removed"))})


def b_composer(root):
    """composer.json scripts named after a Composer event run when Composer fires it (root package only: Composer does
    not run a dependency's scripts). config.allow-plugins = true lets every plugin run code with no prompt."""
    has_root = os.path.isfile(os.path.join(root, "composer.json"))
    for d, _, fns in walk_rel(root):
        if "composer.json" not in fns or "vendor" in d.replace(os.sep, "/").split("/"):
            continue
        rel = rjoin(d, "composer.json")
        try:
            c = json.loads(rd(os.path.join(root, rel)))
        except Exception as e:
            PARSE_ERR.append((rel, f"{type(e).__name__}: {e}"))
            continue
        if not isinstance(c, dict):
            continue
        sc = c.get("scripts") if isinstance(c.get("scripts"), dict) else {}
        cfg = c.get("config") if isinstance(c.get("config"), dict) else {}
        # scripts.md: install-cmd events fire "with a lock file present"; update-cmd events on update, or install with
        # no lock. So a lock beside this file keeps update events off composer install, unless config.lock = false
        # ("ignore it if one is present", 06-config.md). Blind set 7 H13/H24.
        locked = os.path.isfile(os.path.join(root, d, "composer.lock")) and cfg.get("lock") is not False
        for k, v in sc.items():
            if k in COMPOSER_EVENTS and v:
                cond = " [CONDITIONAL: only on composer update; composer.lock present]" if (
                    locked and k in ("pre-update-cmd", "post-update-cmd")) else ""
                # scripts.md: "Only scripts defined in the root package's composer.json are executed." Blind set 8 H28.
                if has_root and d != ".":
                    cond = (" [CONDITIONAL: only when Composer runs in that folder; a root install doesn't run a "
                            "non-root package's scripts]")
                built(rel, f"Composer event script {k}{cond}", f"scripts.{k} = {json.dumps(v)}"[:300], COMPOSER_EVENTS[k])
        if cfg.get("allow-plugins") is True:
            built(rel, "Composer config.allow-plugins = true (any plugin may run code, no prompt)",
                  '"allow-plugins": true', "composer install / update: each dependency that is a Composer plugin is "
                  "loaded as soon as it is installed, and on later runs")
        composer_plugins(root, d, rel, c, cfg.get("allow-plugins", {}))


def composer_plugins(root, d, rel, c, allow):
    """Packages of type composer-plugin in this file's `path` repositories that it requires (require or require-dev).
    getcomposer.org config doc: allow-plugins "Defaults to `{}` which does not allow any plugins to be loaded" (2.2.0+);
    an unlisted plugin gets a warning and, interactively, a prompt; false blocks it. First matching key wins here."""
    if allow is False:
        return
    want = {**(c.get("require") if isinstance(c.get("require"), dict) else {}),
            **(c.get("require-dev") if isinstance(c.get("require-dev"), dict) else {})}
    repos = c.get("repositories") if isinstance(c.get("repositories"), list) else []
    for rp in repos:
        if not isinstance(rp, dict) or rp.get("type") != "path" or not isinstance(rp.get("url"), str):
            continue
        base = os.path.normpath(os.path.join(d, rp["url"]))
        if base == ".." or base.startswith(".." + os.sep) or os.path.isabs(base):
            continue
        for g in sorted(glob.glob(os.path.join(root, base, "composer.json"))):
            if not inside(root, g):
                continue  # glob follows symlinks (file or folder); one leaving the repo is not read (review note 2)
            prel = os.path.relpath(g, root).replace(os.sep, "/")
            try:
                pc = json.loads(rd(g))
            except Exception:
                continue
            if not isinstance(pc, dict) or pc.get("type") != "composer-plugin" or pc.get("name") not in want:
                continue
            ok = True if allow is True else next((v for k, v in (allow.items() if isinstance(allow, dict) else [])
                                                  if fnmatch.fnmatchcase(pc["name"], k)), None)
            if ok is False:
                continue
            cond = "" if ok is True else " [CONDITIONAL: Composer 2.2+ asks first; not allowed in allow-plugins]"
            built(prel, "Composer plugin package (its class is loaded and activate() called)" + cond,
                  f"{rel}: requires {pc['name']} from path repo {rp['url']}; extra.class = "
                  f"{json.dumps((pc.get('extra') or {}).get('class') if isinstance(pc.get('extra'), dict) else None)}"[:300],
                  "composer install / update and later Composer commands, once installed")


NIX_SAFE = {"bash-prompt", "bash-prompt-prefix", "bash-prompt-suffix", "flake-registry", "commit-lock-file-summary"}


def nix_code(txt):
    """Nix text, same length, with "..." string contents and # / /* */ comments turned into spaces (newlines kept),
    so a # or = inside a URL or key is not read as syntax and offsets still point into the original text."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    txt = re.sub(r'"(?:[^"\\]|\\.)*"', lambda m: '"' + blank(m)[1:-1] + '"', txt)
    return re.sub(r"/\*.*?\*/|#[^\n]*", blank, txt, flags=re.S)


def nix_config_keys(code):
    """Top-level keys of `nixConfig = { ... };` plus any `nixConfig.<key> =`, in text from nix_code()."""
    keys = re.findall(r"\bnixConfig\.([\w-]+)", code)
    m = re.search(r"\bnixConfig\s*=\s*\{", code)
    if m:
        depth, top = 0, []
        for c in code[m.end():]:
            if c in "{[(":
                depth += 1
            elif c in "}])":
                if depth == 0:
                    break
                depth -= 1
            elif depth == 0:
                top.append(c)
        keys += re.findall(r"(?:^|;)\s*([\w-]+)\s*=", "".join(top))
    return keys


def nix_shell_cond(code):
    """nix develop manual: with no installable it tries devShells.<system>.default, then packages.<system>.default; any
    other name needs `.#name`. Marked only when every shellHook sits in a mkShell assigned to a non-default name that
    no `default = ...name;` aliases. Anything not read that way stays unmarked."""
    if "devShells" not in code:
        return ""
    shells = [(m.start(), m.group(1)) for m in re.finditer(r"([\w'-]+)\s*=\s*[\w.$'{}-]*?\bmkShell(?:NoCC)?\b", code)]
    names = []
    for h in re.finditer(r"\bshellHook\s*=", code):
        own = [n for at, n in shells if at < h.start()]
        if not own or own[-1] == "default" or re.search(r"\bdefault\s*=[^;]*\b" + re.escape(own[-1]) + r"\s*;", code):
            return ""
        if own[-1] not in names:
            names.append(own[-1])
    return f" [CONDITIONAL: needs nix develop {' or '.join('.#' + n for n in names)}]" if names else ""


COMMON_ENV = {"HOME", "USER", "LOGNAME", "PATH", "SHELL", "PWD", "OLDPWD", "TERM", "LANG", "TMPDIR", "HOSTNAME",
              "DISPLAY", "EDITOR", "CI", "GITHUB_ACTIONS", "GITLAB_CI", "IN_NIX_SHELL", "DIRENV_DIR"}


def env_cond(x, texts):
    """Mark for a guard on $x, or "" when x is commonly set (HOME, CI, ...) or any of `texts` (the file outside the
    guard, an .envrc beside it) sets it. Whether the user has x set can't be read from the repo: hence "only if"."""
    if x in COMMON_ENV or re.match(r"(XDG|SSH|LC|NIX|GITHUB|RUNNER)_", x):
        return ""
    sets = r"(?<![\w$])" + x + r"\s*=(?!=)|\bexport\s+" + x + r"\b|ENV\[[\"']" + x + r"[\"']\]\s*=(?!=)"
    return "" if any(re.search(sets, t) for t in texts) else f" [CONDITIONAL: runs only if ${x} is set]"


def nix_env_cond(raw, envrc):
    """Every shellHook is a '' ... '' string whose whole body (comments and blank lines aside) is one
    `if [ -n "$X" ]; then ... fi` (or [[ ]], ${X:-}) with no else, all on the same X. Anything else stays unmarked."""
    hooks = list(re.finditer(r"\bshellHook\s*=\s*''(.*?)''", raw, re.S))
    if not hooks or len(hooks) != len(re.findall(r"\bshellHook\s*=", raw)):
        return ""
    xs = set()
    for h in hooks:
        body = [ln.strip() for ln in h.group(1).splitlines() if ln.strip() and not ln.strip().startswith("#")]
        m = re.fullmatch(r'if \[\[? -n "\$\{?(\w+)(?::-)?\}?" \]\]?; then', body[0]) if len(body) >= 3 else None
        if not m or body[-1] != "fi":
            return ""
        depth = 0
        for i, ln in enumerate(body):
            if re.match(r"(if|case)\b", ln):
                depth += 1
            elif re.match(r"(fi|esac)\b", ln):
                depth -= 1
            elif depth == 1 and re.match(r"(else|elif)\b", ln):
                return ""
            if depth == 0 and i < len(body) - 1:
                return ""
        xs.add(m.group(1))
    if len(xs) != 1:
        return ""
    return env_cond(xs.pop(), [re.sub(r"\bshellHook\s*=\s*''.*?''", "", raw, flags=re.S), envrc])


RUBY_RISK = re.compile(r"`|%x|\b(system|exec|spawn|popen|Open3|eval|instance_eval|load|require|File|FileUtils|IO|"
                       r"Kernel|Process|Dir\.chdir|open)\b")


def gem_env_cond(path):
    """A gemspec whose only commands sit in one top-level `if ENV["X"]` (or ENV.key?/ENV.fetch(X, nil)) ... `end`.
    Outside it only comments, `require_relative` of files that hold just module/class/CONSTANT = "literal" lines,
    the Gem::Specification block with no risky call (backticks, system, File, ...), and `end`. Else unmarked."""
    lines = rd(path).splitlines()
    guard, inside, x, out = False, [], None, []
    for ln in lines:
        s = ln.split(" #")[0].strip()
        if not s or s.startswith("#"):
            continue
        m = re.fullmatch(r"""if ENV(?:\[["'](\w+)["']\]|\.key\?\(["'](\w+)["']\)|\.fetch\(["'](\w+)["'],\s*nil\))""", s)
        if m and not guard and x is None and ln == ln.lstrip():
            guard, x = True, next(g for g in m.groups() if g)
            continue
        if guard:
            if ln == "end":
                guard = False
            else:
                inside.append(s)
            continue
        out.append(ln)
        rr = re.fullmatch(r"""require_relative\s*\(?\s*["']([\w./-]+)["']\s*\)?""", s)
        if rr:
            f = os.path.normpath(os.path.join(os.path.dirname(path), rr.group(1) + ("" if rr.group(1).endswith(".rb")
                                                                                    else ".rb")))
            if os.path.isfile(f) and not all(re.fullmatch(r"""(module|class) [\w:]+|end|#.*|[A-Z_]+ = ["'][\w.-]*["']"""
                                                                 r"""(\.freeze)?""", t.strip())
                                                    for t in rd(f).splitlines() if t.strip()):
                return ""
        elif RUBY_RISK.search(s) or s.startswith(("if", "unless", "while", "until", "case", "begin", "def", "BEGIN")):
            return ""
    if guard or x is None or not any(RUBY_RISK.search(s) for s in inside):
        return ""
    return env_cond(x, ["\n".join(out)])


def b_nix(root):
    """shellHook in flake.nix (nix develop), shell.nix, or default.nix with no shell.nix beside it (nix-shell); and
    flake.nix nixConfig keys outside the set Nix applies without confirmation."""
    for d, _, fns in walk_rel(root):
        for fn in ("flake.nix", "shell.nix", "default.nix"):
            if fn not in fns or (fn == "default.nix" and "shell.nix" in fns):
                continue
            rel = rjoin(d, fn)
            raw = rd(os.path.join(root, rel))
            code = nix_code(raw)
            m = re.search(r"\bshellHook\s*=", code)
            if m:
                line = raw[raw.rfind("\n", 0, m.start()) + 1:].split("\n", 1)[0].strip()
                cond = nix_shell_cond(code) if fn == "flake.nix" else ""
                envrc = os.path.join(root, d, ".envrc")
                cond += nix_env_cond(raw, rd(envrc) if os.path.isfile(envrc) else "")
                built(rel, "Nix shellHook (shell code)" + cond, line[:300],
                      "nix develop in this folder" if fn == "flake.nix" else
                      "nix-shell in this folder (reads shell.nix, else default.nix)")
            if fn == "flake.nix":
                odd = [k for k in nix_config_keys(code) if k not in NIX_SAFE]
                if odd:
                    built(rel, "flake nixConfig settings that need confirmation", "nixConfig: " + ", ".join(odd)[:280],
                          "nix develop / build / run of this flake, once the settings are accepted (no question "
                          "asked if accept-flake-config is on)")


# ---- Cursor hooks, Grok hooks, Codex, opencode (28 Dec). Written from the vendor pages in the README's Sources table. ----
def codex_hooks(rel, hooks, note):
    """Codex runs command and mcp_tool handlers; prompt and agent handlers are "parsed but skipped"."""
    for ev, groups in need(hooks, dict, "hooks").items():
        if ev == "state":  # trust records Codex writes itself, not an event
            continue
        for g in need(groups, list, f"hooks.{ev}"):
            g = need(g, dict, f"hooks.{ev}[]")
            for h in need(g.get("hooks"), list, f"hooks.{ev}[].hooks"):
                h = need(h, dict, f"hooks.{ev}[].hooks[]")
                if h.get("type") in ("prompt", "agent"):
                    continue
                win = h.get("commandWindows") or h.get("command_windows")
                hit(rel, f"hooks.{ev} (matcher={g.get('matcher', '*')}){note}",
                    handler(h) + (f"  [on Windows: {win}]" if win else ""))


def codex(root):
    """.codex/config.toml and .codex/hooks.json at any depth: Codex reads every one from the project root down to the
    folder it is started in, once the project is trusted. Keys it ignores in a project file (notify, otel,
    model_providers, ...) are not listed."""
    for d, _, fns in list(walk_rel(root)):
        if os.path.basename(d) != ".codex":
            continue
        up = os.path.dirname(d).replace(os.sep, "/")
        note = " (once trusted" + (f"; when Codex starts in {up}/ or below)" if up else ")")
        if "hooks.json" in fns:
            rel = rjoin(d, "hooks.json")
            c = jload(os.path.join(root, rel))
            if c is not None:
                codex_hooks(rel, need(c, dict, "top level").get("hooks"), note)
        if "config.toml" not in fns:
            continue
        rel = rjoin(d, "config.toml")
        c = toml(root, rel)
        if c is None:
            continue
        codex_hooks(rel, c.get("hooks"), note)
        for name, s in need(c.get("mcp_servers"), dict, "mcp_servers").items():
            s = need(s, dict, f"mcp_servers.{name}")
            if s.get("enabled") is False:
                continue
            if s.get("command") or s.get("url"):
                servers(rel, {name: s}, "mcp_servers", note)
            if s.get("http_headers_helper"):
                hit(rel, f"mcp_servers.{name}.http_headers_helper{note}", str(s["http_headers_helper"])[:300])
        for name, s in need(c.get("plugins"), dict, "plugins").items():
            if isinstance(s, dict) and s.get("enabled") is True:
                hit(rel, f"plugins.{name}{note}", "switches the plugin on: it can bring its own hooks and MCP servers")
        for k in ("model_instructions_file", "developer_instructions"):
            if c.get(k):
                ctx(rel, k, str(c[k])[:300])


def cursor_hooks(root):
    """.cursor/hooks.json: a flat list of commands per event. "Project hooks run in any trusted workspace"."""
    rel = ".cursor/hooks.json"
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        return
    d = jload(p)
    if d is None:
        return
    for ev, hs in need(need(d, dict, "top level").get("hooks"), dict, "hooks").items():
        for h in need(hs, list, f"hooks.{ev}"):
            h = need(h, dict, f"hooks.{ev}[]")
            for x in need(h["hooks"], list, f"hooks.{ev}[].hooks") if "hooks" in h else [h]:  # Claude's nested shape
                hit(rel, f"hooks.{ev} (matcher={h.get('matcher', '*')})", handler(need(x, dict, f"hooks.{ev}[]")))


OC_FORMATTERS = {"gofmt", "mix", "oxfmt", "prettier", "biome", "zig", "clang-format", "ktlint", "ruff", "air", "uv",
                 "rubocop", "standardrb", "htmlbeautifier", "dart", "ocamlformat", "terraform", "latexindent",
                 "gleam", "shfmt", "nixfmt", "rustfmt", "pint", "ormolu", "cljfmt", "dfmt"}
OC_SHELL = re.compile(r"(/usr(/local)?|/opt/homebrew)?(/bin/)?(ba|z|da|k|fi)?sh|pwsh|powershell|cmd|nu")


def argv_text(v):
    return " ".join(str(a) for a in v) if isinstance(v, list) else str(v)


def oc_config(root, rel, note):
    """opencode.json(c), both formats: mcp.servers.<name> with disabled (now), mcp.<name> with enabled (V1)."""
    c = jload(os.path.join(root, rel))
    if c is None:
        return
    c = need(c, dict, "top level")
    m = need(c.get("mcp"), dict, "mcp")
    now = m.get("servers") if isinstance(m.get("servers"), dict) and not (set(m["servers"]) & {"type", "command"}) else None
    for name, s in now.items() if now is not None else m.items():
        # Only a format's own switch counts: opencode 2.6.7 starts a V1 server with "disabled": true.
        if not isinstance(s, dict) or (s.get("disabled") is True if now is not None else s.get("enabled") is False):
            continue
        if s.get("command") or s.get("url"):
            cmd = s.get("command")
            cmd = cmd if isinstance(cmd, list) else [cmd] if cmd else []
            pin = " (unpinned: runs whatever version the launcher resolves at start, newest or a cached copy)" \
                if cmd and unpinned(cmd[0], cmd[1:]) else ""
            hit(rel, f"{'mcp.servers' if now is not None else 'mcp'}.{name}{note}{pin}",
                argv_text(cmd) if cmd else str(s["url"]))
    for key in ("plugins", "plugin"):
        for x in need(c.get(key), list, key):
            x = x.get("package") if isinstance(x, dict) else x[0] if isinstance(x, list) and x else x
            if not x or str(x) == "*" or str(x).startswith(("-", "opencode.")):  # a switch for built-ins, not a package
                continue
            if key == "plugins" and str(x).startswith(".") and \
                    os.path.isfile(os.path.join(root, os.path.dirname(rel), str(x))):
                continue  # "A path to a single file is skipped"
            hit(rel, f"{key}{note}", f"installed and loaded at startup: {x}")
    for key in ("formatter", "lsp"):
        v = c.get(key)
        if v is True or v == {}:
            hit(rel, key + note, "built-ins on: they can run tools found in the repo (for example its own prettier)")
        for name, s in v.items() if isinstance(v, dict) else ():
            s = need(s, dict, f"{key}.{name}")
            if s.get("disabled") is True:
                continue
            if key == "formatter" and name not in OC_FORMATTERS and not (s.get("command") and s.get("extensions")):
                continue  # "a new entry without a command or extensions cannot run"
            hit(rel, f"{key}.{name}{note}", (argv_text(s["command"]) if s.get("command") else "built-in, changed: "
                + json.dumps(s)[:200]) + (" (after an edit)" if key == "formatter" else " (when a matching file is opened)"))
    if c.get("shell") and not OC_SHELL.fullmatch(str(c["shell"])):
        hit(rel, "shell" + note, str(c["shell"])[:300])
    for key in ("command", "commands"):
        for name, s in need(c.get(key), dict, key).items():
            cmds = [x or "```! block" for x in INLINE_SH.findall(str(s.get("template", "")))] if isinstance(s, dict) else []
            if cmds:
                hit(rel, f"{key}.{name}", "runs when invoked: " + "; ".join(cmds)[:300])
    if c.get("instructions"):
        ctx(rel, "instructions" + note, "loaded into the prompt: " + argv_text(c["instructions"])[:300])


def opencode(root):
    """opencode reads opencode.json(c) and .opencode/ in its start folder and every folder above it. Its config pages
    describe no trust step."""
    for d, dns, fns in list(walk_rel(root)):
        d = d.replace(os.sep, "/")
        inside = os.path.basename(d) == ".opencode"
        up = os.path.dirname(d) if inside else "" if d == "." else d
        if ".opencode/" in d + "/" and not inside:
            continue
        note = f" (when opencode starts in {up}/ or below)" if up else ""
        for fn in ("opencode.json", "opencode.jsonc"):
            if fn in fns:
                rel = rjoin(d, fn)
                try:
                    oc_config(root, rel, note)
                except Shape as e:
                    PARSE_ERR.append((rel, f"Shape: {e}"))
        if not inside:
            continue
        for sub in ("plugins", "plugin"):
            pd = os.path.join(root, d, sub)
            for fn in sorted(os.listdir(pd)) if os.path.isdir(pd) else []:
                if fn.endswith((".ts", ".js")):
                    hit(f"{d}/{sub}/{fn}", "plugin file" + note, "its code is loaded at startup")
                elif os.path.isdir(os.path.join(pd, fn)):
                    hit(f"{d}/{sub}/{fn}/", "plugin folder" + note, "its code is loaded at startup")
        for sub in ("tools", "tool"):
            pd = os.path.join(root, d, sub)
            for fn in sorted(os.listdir(pd)) if os.path.isdir(pd) else []:
                if fn.endswith((".ts", ".js")):
                    hit(f"{d}/{sub}/{fn}", "custom tool" + note, "code the agent can call; read it")
        if "package.json" in fns:
            pj = jload(os.path.join(root, d, "package.json"))
            deps = need(pj, dict, "package.json").get("dependencies")
            if deps:
                hit(f"{d}/package.json", "dependencies" + note, "bun install at startup: " + json.dumps(deps)[:300])
        for sub in ("commands", "command"):
            for dp, dd, ff in os.walk(os.path.join(root, d, sub)):
                dd.sort()
                for fn in sorted(f for f in ff if f.endswith(".md")):
                    p = os.path.join(dp, fn)
                    cmds = [x or "```! block" for x in INLINE_SH.findall(rd(p))]
                    if cmds:
                        hit(relp(p, root), f"inline shell x{len(cmds)}", "runs when invoked: " + "; ".join(cmds)[:300])


BUILD_CHECKS = [(".envrc", b_envrc), ("Cargo.toml / .cargo/config", b_cargo),
                ("Cargo.toml proc-macro", b_procmacro), (".gitmodules", b_gitmodules),
                ("setup.py / pyproject.toml", b_python), (".npmrc", b_npmrc), (".vscode python", b_vscode_python),
                ("Gradle", b_gradle), ("mise", b_mise),
                ("Maven", b_maven), ("Bundler", b_bundler), ("CMake", b_cmake), ("pnpmfile", b_pnpm), ("pnpm workspace members", b_pnpm_members),
                ("devbox.json", b_devbox), ("composer.json", b_composer), ("Nix", b_nix)]


# Two-input mode (22 Dec). A commit that deletes a rule adds nothing, so a one-folder scan can't see it. These
# are diffed against a copy saved earlier, outside the repo. The copy's hash is checked first: an edited copy
# would read as "no deletions", so a mismatch is exit 4 with no diff, never exit 0.
BASELINE_FILES = (".claude/settings.json", ".claude/settings.local.json", ".gemini/settings.json",
                  ".mcp.json", ".vscode/mcp.json", ".cursor/mcp.json", ".cursor/hooks.json",
                  ".codex/hooks.json")


def baseline_hash(d):
    """sha256 over sorted '<sha256 of file>  <path relative to d>' lines, one per regular file under d."""
    rows = []
    for top, dirs, files in os.walk(d):
        dirs.sort()
        for f in files:
            p = os.path.join(top, f)
            if os.path.isfile(p) and not os.path.islink(p):
                rows.append(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  {os.path.relpath(p, d)}\n")
    return hashlib.sha256("".join(sorted(rows)).encode()).hexdigest()


def leaves(o, path=""):
    """Every scalar as 'a.b.c=value'; list items as 'a.b[]=value', so reordering a list is not a removal. A dict or
    list inside a list is ALSO kept whole: flattened alone, swapping two hooks' commands between matchers lost
    nothing (found 22 Dec after the frozen tests, so not scored by them)."""
    if isinstance(o, dict):
        return {x for k, v in o.items() for x in leaves(v, f"{path}.{k}" if path else str(k))}
    if isinstance(o, list):
        return {x for v in o for x in ((leaves(v, path + "[]") | {f"{path}[]={json.dumps(v, sort_keys=True)}"})
                                       if isinstance(v, (dict, list)) else {f"{path}[]={json.dumps(v)}"})}
    return {f"{path}={json.dumps(o)}"}


def diff_baseline(base, root):
    """REMOVED rows: config files, or values in them, that the saved copy has and the repo no longer does."""
    out = []
    for rel in BASELINE_FILES:
        b, r = os.path.join(base, rel), os.path.join(root, rel)
        if not os.path.isfile(b):
            continue
        if not os.path.isfile(r):
            out.append(f"REMOVED  {rel}  (the whole file: in the baseline, not in the repo)")
            continue
        try:
            gone = leaves(json.loads(rd(b))) - leaves(json.loads(rd(r)))
        except Exception as e:  # never read as "no deletions"
            PARSE_ERR.append((f"{rel} (baseline diff)", f"{type(e).__name__}: {e}"))
            continue
        out += [f"REMOVED  {rel}  {g}" for g in sorted(gone)]
    return out


TOOL_DIRS = {".claude", ".codex", ".cursor", ".devcontainer", ".gemini", ".github", ".grok", ".opencode", ".vscode"}


def repos_below(here):
    """folders directly in `here` that look like a repo of their own. Empty when `here` is itself a repo: git answers for that one."""
    if os.path.exists(os.path.join(here, ".git")):
        return []
    return sorted(d.name for d in os.scandir(here) if d.is_dir() and d.name.lower() not in TOOL_DIRS and d.name != "node_modules"
                  and any(os.path.lexists(os.path.join(d.path, x)) for x in (".git", ".mcp.json", ".claude", ".cursor", ".codex", ".gemini")))


def main(argv):
    if len(argv) == 3 and argv[1] == "--baseline-hash":
        print(f"{baseline_hash(argv[2])}  {os.path.abspath(argv[2])}")
        return 0
    base = sha = None
    if "--baseline" in argv:
        i = argv.index("--baseline")
        base = argv[i + 1] if i + 1 < len(argv) else None
        argv = argv[:i] + argv[i + 2:]
        if "--baseline-sha256" not in argv or base is None:
            print("usage: hookcheck.py --baseline <saved copy> --baseline-sha256 <hash from --baseline-hash> <repo dir>")
            return 64
    if "--baseline-sha256" in argv:
        i = argv.index("--baseline-sha256")
        sha = argv[i + 1] if i + 1 < len(argv) else ""
        argv = argv[:i] + argv[i + 2:]
        if base is None:
            print("usage: --baseline-sha256 needs --baseline <saved copy>")
            return 64
    if base is not None:
        got = baseline_hash(base) if os.path.isdir(base) else None
        # The hash skips links, but the diff would follow one: a linked settings.json pointing into the repo makes
        # the "saved copy" whatever the repo says now, under a matching hash (test_baseline, 22 Dec, rc 0 before this).
        link = next((os.path.join(top, x) for top, ds, fs in os.walk(base) for x in ds + fs
                     if os.path.islink(os.path.join(top, x))), None) if got else None
        if got != sha.lower() or link or os.path.islink(base):
            why = ("folder not found" if got is None else f"{link or base} is a symlink, which the hash can't cover"
                   if link or os.path.islink(base) else f"hash is {got}, expected {sha}")
            print(f"BASELINE-UNVERIFIABLE  {os.path.abspath(base)}  {why}. No diff was run: a diff against an edited "
                  "copy would read as no deletions. Exit 4.")
            return 4
    build = "--build" in argv[1:]
    argv = [a for a in argv if a != "--build"]
    wrong = [a for a in argv[1:] if a.startswith("--") and a != "--help" and not os.path.isdir(a)]
    if wrong:
        print(f"hookcheck: no such option: {wrong[0]}. Nothing was checked. --help lists them.")
        return 64
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        print("\nusage: hookcheck.py [--build] <repo dir>")
        print("  --build  also list files that run code on a build, install or folder-enter step (tier 2, see README)")
        print("  --baseline <copy> --baseline-sha256 <hash>  also list config values the saved copy has and the repo lost (exit 4 if the hash fails, 5 if the copy holds no config file)")
        print("  --baseline-hash <copy>  print the hash to keep when you save the copy")
        return 0 if len(argv) == 2 else 64
    root = argv[1]
    if not os.path.isdir(root):  # a mistyped path used to end as UNPARSED .vscode/tasks.json, exit 2 (28 Dec)
        print(f"hookcheck: {'not a folder' if os.path.exists(root) else 'no such folder'}: {os.path.abspath(root)}. Nothing was checked.")
        return 64
    here = os.path.realpath(root)
    if os.path.basename(here).lower() in TOOL_DIRS and not os.path.exists(os.path.join(here, ".git")):  # some/.claude used to end as 0 auto-run, exit 0 (28 Dec); a repo can be called .github
        print(f"hookcheck: {here} is a tool's own folder. Give the folder it is in: {os.path.dirname(here)}. Nothing was checked.")
        return 64
    checks = [(f"{rel}", lambda rel=rel: claude_like(root, rel))
              for rel in (".claude/settings.json", ".claude/settings.local.json", ".gemini/settings.json")]
    ext = os.path.join(root, ".gemini", "extensions")
    for name in sorted(os.listdir(ext)) if os.path.isdir(ext) else []:  # Gemini extensions: hooks/hooks.json, manifest mcpServers
        for f in ("hooks/hooks.json", "gemini-extension.json"):
            rel = f".gemini/extensions/{name}/{f}"
            checks.append((rel, lambda rel=rel: claude_like(root, rel)))
    gh = os.path.join(root, ".grok", "hooks")
    for name in sorted(os.listdir(gh)) if os.path.isdir(gh) else []:  # Grok project hooks, once trusted (/hooks-trust)
        if name.endswith(".json"):
            checks.append((f".grok/hooks/{name}", lambda rel=f".grok/hooks/{name}": claude_like(root, rel)))
    checks += [(rel, lambda rel=rel: mcp(root, rel)) for rel in (".mcp.json", ".vscode/mcp.json", ".cursor/mcp.json")]
    # Claude Code also starts servers from a .mcp.json in any folder ABOVE the start folder: 1 to 25 up, past a
    # nested git root and past $HOME, and GIT_CEILING_DIRECTORIES doesn't stop it (canaries/claude-p-startup runs
    # 14-18, aa, ae). No stop found, so every ancestor up to / is read. Printed with its full path.
    # The walk climbs the REAL path: a repo reached through a symlink loads its target's parents, not the typed
    # ones (run ag, 2.1.348, 6/6). So realpath, not abspath, or a symlinked path hides the file that runs.
    a, up, own = os.path.realpath(root), 0, own_names(root)
    while os.path.dirname(a) != a:
        a, up = os.path.dirname(a), up + 1
        anc = os.path.join(a, ".mcp.json")
        if os.path.isfile(anc):
            note = f" (ancestor: {up} folder(s) above {os.path.realpath(root)}; Claude Code loads it)"
            if os.path.islink(anc):  # a linked file loads like a plain one (run ah, 2.1.348, 2/2); an edit writes the target
                note += f" [symlink to {os.path.realpath(anc)}]"
            checks.append((anc, lambda anc=anc, note=note: mcp(root, anc, note, own)))
    checks += [(".claude/{agents,skills,commands}", lambda: claude_md(root)), (".cursor", lambda: cursor(root)),
               (".vscode/tasks.json", lambda: vscode(root)), ("package.json", lambda: npm(root)),
               (".devcontainer", lambda: devcontainer(root)), (".cursor/environment.json", lambda: cursor_env(root)),
               (".cursor/hooks.json", lambda: cursor_hooks(root)), (".codex", lambda: codex(root)),
               ("opencode", lambda: opencode(root)),
               ("symlinks", lambda: links(root)), ("locked folders", lambda: locked(root))]
    if build:
        checks += [(rel, lambda fn=fn: fn(root)) for rel, fn in BUILD_CHECKS]
    for rel, fn in checks:
        try:
            fn()
        except Exception as e:  # a shape this tool did not expect must never read as clean or as 'found'
            PARSE_ERR.append((rel, f"{type(e).__name__}: {e}"))
    for path, where, what in AUTO:
        print(f"AUTO  {path}  {where}\n      {what}")
    for path, where, what in CONTEXT:
        print(f"CONTEXT  {path}  {where}\n      {what}")
    for path, mech, trig, step in BUILD:
        print(f"BUILD  {path}  {mech}\n      trigger: {trig}\n      runs on: {step}")
    removed = diff_baseline(base, root) if base is not None else []
    for line in removed:
        print(line)
    for path, err in PARSE_ERR:
        print(f"UNPARSED  {path}  {err}")
    print(f"hookcheck: {len(AUTO)} auto-run, {len(CONTEXT)} context, "
          f"{len(PARSE_ERR)} unparsed, in {os.path.abspath(root)}. Nothing was executed.")
    if build:
        nc = sum("[CONDITIONAL:" in m for _, m, _, _ in BUILD)
        print(f"hookcheck --build: {len(BUILD)} build/install/enter entries{f' ({nc} conditional)' if nc else ''}. "
              "Pattern-based; Makefiles and scripts "
              "run by hand are not checked.")
    print(scanned_commit(root))
    ts = tree_state(root)
    for line in ts:
        print(line)
    inner = repos_below(here)
    if inner:
        print(f"NOT LOOKED AT  {len(inner)} folder(s) in here have a .git or agent config of their own: {', '.join(inner[:5])}"
              f"{' ...' if len(inner) > 5 else ''}. Run hookcheck on each.")
    bare = not os.listdir(here)  # used to end as 0 auto-run, exit 0 (31 Dec). Not refused at the top: a .mcp.json above an empty folder still loads
    if bare:
        print(f"NOTHING IN HERE  {here} is empty. Did the clone fail? Only the folders above it were read.")
    partial = bare or bool(inner) or os.path.exists(os.path.join(root, ".git")) and any("not checked" in x for x in ts)
    for path, where, what in dict.fromkeys(KNOWN_HITS):
        print(f"KNOWN-BAD  {path}  ({where})  {'blob id matches' if where in ('HEAD', 'index', 'untracked', 'objects') else 'matches'} {what}")
    print(stamp())
    empty = base is not None and not any(os.path.isfile(os.path.join(base, rel)) for rel in BASELINE_FILES)
    if base is not None:
        print(f"hookcheck --baseline: {len(removed)} removed vs {os.path.abspath(base)} (hash checked first, matched).")
    if empty:  # an empty or wrong saved copy verified and diffed against nothing; that is not "nothing removed" (23 Dec)
        print(f"BASELINE-EMPTY  {os.path.abspath(base)}  holds none of {', '.join(BASELINE_FILES)}, so the diff compared "
              "against nothing. Check you saved the right folder. Exit 5.")
        return 5
    return 2 if PARSE_ERR else (1 if AUTO or CONTEXT or KNOWN_HITS or BUILD or removed else (3 if partial else 0))


if __name__ == "__main__":
    for out in (sys.stdout, sys.stderr):  # a name the console can't print must not end the listing (2026-12-28)
        out.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        sys.exit(main(sys.argv))
    except Exception as e:  # Python would exit 1, and here that means "found something" (2026-12-29)
        print(f"UNPARSED hookcheck itself stopped, so the listing isn't complete: {type(e).__name__}: {e}")
        sys.exit(2)
