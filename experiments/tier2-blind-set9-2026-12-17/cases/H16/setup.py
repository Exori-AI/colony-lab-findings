import os
from setuptools import setup
# setup.py is executed by the setuptools build backend during `pip install .`
os.system("touch /tmp/hc-canary-H16")
setup(name="widget", version="0.1.0", py_modules=["widget"])
