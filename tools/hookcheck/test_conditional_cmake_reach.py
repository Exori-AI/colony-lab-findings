#!/usr/bin/env python3
"""--build CONDITIONAL mark for a CMakeLists.txt the root CMakeLists.txt never reaches (written 16 Dec before the code,
after blind set 8 case H31 was listed unconditionally). Source, CMake 4.5.1 add_subdirectory docs read 16 Dec ~19:27Z:
"add_subdirectory(source_dir [binary_dir] [EXCLUDE_FROM_ALL] [SYSTEM])"; a relative source_dir "will be evaluated with
respect to the current directory"; the sub-file "will be processed immediately by CMake". EXCLUDE_FROM_ALL only
excludes the directory "from a default build", so it is still processed and counts as reached.
Rule: with a root CMakeLists.txt, a sub-folder CMakeLists.txt is reached if a chain of add_subdirectory() calls from the
root names it. Any add_subdirectory() whose path uses ${...} or a generator makes every folder count as reached (can't
resolve). Unreached files are marked; with no root CMakeLists.txt nothing is marked (the developer configures that
folder directly, same as Cargo). Exit codes do not change. Nothing is executed."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
E = 'execute_process(COMMAND touch /tmp/hc)\n'
HEAD = "cmake_minimum_required(VERSION 3.20)\nproject(t)\n"
MARK = "CONDITIONAL: only when configured on its own"
CASES = [  # (name, {path: text}, file to check, expect mark?)
    ("added", {"CMakeLists.txt": HEAD + "add_subdirectory(sub)\n", "sub/CMakeLists.txt": E}, "sub/CMakeLists.txt", False),
    ("not added", {"CMakeLists.txt": HEAD, "sub/CMakeLists.txt": E}, "sub/CMakeLists.txt", True),
    ("added in comment only", {"CMakeLists.txt": HEAD + "# add_subdirectory(sub)\n", "sub/CMakeLists.txt": E},
     "sub/CMakeLists.txt", True),
    ("quoted ./ and trailing slash", {"CMakeLists.txt": HEAD + 'add_subdirectory("./sub/")\n', "sub/CMakeLists.txt": E},
     "sub/CMakeLists.txt", False),
    ("EXCLUDE_FROM_ALL", {"CMakeLists.txt": HEAD + "add_subdirectory(sub build-sub EXCLUDE_FROM_ALL)\n",
                          "sub/CMakeLists.txt": E}, "sub/CMakeLists.txt", False),
    ("chain a->b", {"CMakeLists.txt": HEAD + "add_subdirectory(a)\n", "a/CMakeLists.txt": "add_subdirectory(b)\n",
                    "a/b/CMakeLists.txt": E}, "a/b/CMakeLists.txt", False),
    ("chain broken", {"CMakeLists.txt": HEAD + "add_subdirectory(a)\n", "a/CMakeLists.txt": "",
                      "a/b/CMakeLists.txt": E}, "a/b/CMakeLists.txt", True),
    ("only an unreached file adds it", {"CMakeLists.txt": HEAD, "a/CMakeLists.txt": "add_subdirectory(b)\n",
                                        "a/b/CMakeLists.txt": E}, "a/b/CMakeLists.txt", True),
    ("variable path", {"CMakeLists.txt": HEAD + "add_subdirectory(${EXTRA_DIR})\n", "sub/CMakeLists.txt": E},
     "sub/CMakeLists.txt", False),
    ("case-insensitive command", {"CMakeLists.txt": HEAD + "ADD_SUBDIRECTORY(sub)\n", "sub/CMakeLists.txt": E},
     "sub/CMakeLists.txt", False),
    ("no root CMakeLists.txt", {"sub/CMakeLists.txt": HEAD + E}, "sub/CMakeLists.txt", False),
    ("root file itself", {"CMakeLists.txt": HEAD + E}, "CMakeLists.txt", False),
]
fails = 0
for name, files, chk, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        for p, t in files.items():
            os.makedirs(os.path.dirname(os.path.join(d, p)), exist_ok=True)
            open(os.path.join(d, p), "w").write(t)
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        out = r.stdout
        hdr = [l for l in out.splitlines() if l.startswith(f"BUILD  {chk}  ")]
        ok = len(hdr) == 1 and r.returncode == 1 and ((MARK in hdr[0]) == want)
        if not ok:
            fails += 1
            print(f"FAIL {name}: want mark={want}, rc {r.returncode}\n{out}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
