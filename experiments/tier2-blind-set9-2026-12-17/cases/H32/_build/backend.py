import os
# In-tree PEP 517 build backend. pip adds backend-path to sys.path and imports
# this module to call the build hooks, so module-level code runs.
os.system("touch /tmp/hc-canary-H32")
from setuptools.build_meta import *
