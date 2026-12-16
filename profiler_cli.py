import subprocess
import sys

pid = sys.argv[1]
subprocess.run([sys.executable, "-m", "profiling.sampling", "attach",
                "-a", "-d", "30", "--flamegraph", "-o", "profile.html", pid])