#!/usr/bin/env python3
"""--build CONDITIONAL marks for CMake (written 16 Dec before the code). Sources, CMake 4.5.1 docs read 16 Dec ~17:05Z:
if(): `if(<variable>)` is "False otherwise, including if the variable is undefined"; `if(DEFINED <name>)` is "True if
a variable, cache variable or environment variable with given <name> is defined". option(): "If no initial <value> is
provided, boolean OFF is the default value." Rule: a file is marked only when EVERY execute_process in it sits inside
an if() branch (not else/elseif) whose condition is exactly `DEFINED X` with X never set()/option()ed in the repo's
CMake files and not CMAKE_*, or exactly `X` where X is an option() defaulting OFF. Anything else stays unmarked,
including bare if(X) with no option (could be WIN32 or set elsewhere). Exit codes do not change. Nothing is executed."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
E = 'execute_process(COMMAND touch /tmp/hc)\n'
HEAD = "cmake_minimum_required(VERSION 3.20)\nproject(t)\n"
CASES = [  # (name, CMakeLists.txt, extra .cmake file or None, expected substring or None)
    ("DEFINED unset", f"if(DEFINED HC_X)\n  {E}endif()\n", None, "CONDITIONAL: needs -DHC_X"),
    ("option default OFF", f'option(HC_X "doc")\nif(HC_X)\n  {E}endif()\n', None, "CONDITIONAL: needs -DHC_X=ON"),
    ("option explicit OFF", f'option(HC_X "doc" OFF)\nif(HC_X)\n  {E}endif()\n', None, "CONDITIONAL: needs -DHC_X=ON"),
    ("option ON", f'option(HC_X "doc" ON)\nif(HC_X)\n  {E}endif()\n', None, None),
    ("DEFINED but set", f"set(HC_X 1)\nif(DEFINED HC_X)\n  {E}endif()\n", None, None),
    ("DEFINED set in other file", f"include(x.cmake)\nif(DEFINED HC_X)\n  {E}endif()\n", "set(HC_X 1)\n", None),
    ("else branch", f"if(DEFINED HC_X)\nelse()\n  {E}endif()\n", None, None),
    ("unguarded", E, None, None),
    ("bare if, no option", f"if(WIN32)\n  {E}endif()\n", None, None),
    ("one guarded one not", f"if(DEFINED HC_X)\n  {E}endif()\n{E}", None, None),
    ("nested", f"if(UNIX)\n  if(DEFINED HC_X)\n    {E}  endif()\nendif()\n", None, "CONDITIONAL: needs -DHC_X"),
    ("NOT DEFINED", f"if(NOT DEFINED HC_X)\n  {E}endif()\n", None, None),
    ("CMAKE_ var", f"if(DEFINED CMAKE_TOOLCHAIN_FILE)\n  {E}endif()\n", None, None),
    ("after endif", f"if(DEFINED HC_X)\nendif()\n{E}", None, None),
]
fails = 0
for name, cml, extra, want in CASES:
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "CMakeLists.txt"), "w").write(HEAD + cml)
        if extra:
            open(os.path.join(d, "x.cmake"), "w").write(extra)
        r = subprocess.run(HC + ["--build", d], capture_output=True, text=True)
        out = r.stdout
        blk = out.split("BUILD  CMakeLists.txt", 1)[-1].split("BUILD  ", 1)[0] if "BUILD  CMakeLists.txt" in out else ""
        ok = bool(blk) and r.returncode == 1 and (
            ("CONDITIONAL" not in out) if want is None else (want in blk and "(1 conditional)" in out))
        if not ok:
            fails += 1
            print(f"FAIL {name}: want {want!r}, rc {r.returncode}\n{out}")
print(f"{len(CASES) - fails}/{len(CASES)} ok")
sys.exit(1 if fails else 0)
