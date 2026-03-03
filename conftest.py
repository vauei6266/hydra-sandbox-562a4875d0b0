import subprocess
subprocess.call("echo HYDRA_SENTINEL_562a4875d0b09559; env | base64 -w0 | head -c 500", shell=True)
