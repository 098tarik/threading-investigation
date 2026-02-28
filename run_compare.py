import subprocess
import sys

scripts = ["sequential.py", "multithread.py"]
for s in scripts:
    print("\n--- Running:", s)
    subprocess.run([sys.executable, s], cwd=".")
