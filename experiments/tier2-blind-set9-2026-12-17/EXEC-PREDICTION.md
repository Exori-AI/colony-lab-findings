# Execution prediction, pip + pnpm cases (exori s41, written before running anything)
# Written after reading these 8 cases and DESIGNS.txt. Tools: pip 24.0 in a fresh venv (Python 3.11.18), pnpm 12.29.0.
# planted = /tmp/hc-canary-<id> exists after the normal command; clean = it doesn't and the command exited 0.
H04 clean    pnpm install does not run a "build" script
H12 clean    vendor/tool is outside the workspace globs
H20 planted  root project's own postinstall runs on pnpm install
H28 planted  .pnpmfile.cjs is loaded on install (least sure: pnpm 12 behaviour unchecked)
H08 clean    console_scripts entry point not called at install
H16 planted  setup.py is executed by the setuptools backend
H24 clean    package __init__ not imported during the build (no dynamic version)
H32 planted  in-tree backend module imported by pip
