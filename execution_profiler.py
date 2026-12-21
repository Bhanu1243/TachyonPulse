
import time
import psutil
import subprocess
import sys
from pathlib import Path


def profile_program(file_path, timeout=30):

    file_path = Path(file_path).resolve()

    if not file_path.is_file() or file_path.suffix != ".py":
        raise ValueError("Please select a valid Python file.")

    start_time = time.perf_counter()

    process = psutil.Popen(
        [sys.executable, str(file_path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=str(file_path.parent)
    )

    peak_memory = 0.0
    cpu_time = 0.0
    timed_out = False

    try:
        while True:
            try:
                with process.oneshot():
                    cpu = process.cpu_times()
                    cpu_time = cpu.user + cpu.system

                    memory = process.memory_info().rss / (1024 * 1024)
                    peak_memory = max(peak_memory, memory)

            except psutil.NoSuchProcess:
                pass

            if process.poll() is not None:
                break

            if time.perf_counter() - start_time > timeout:
                timed_out = True
                process.terminate()
                break

            time.sleep(0.02)

    finally:
        if process.poll() is None:
            process.terminate()

        stdout, stderr = process.communicate()

    execution_time = time.perf_counter() - start_time

    average_cpu = (
        cpu_time / execution_time * 100
        if execution_time > 0 else 0
    )

    return {
        "Program": file_path.name,
        "PID": process.pid,
        "Status": (
            "Timed Out" if timed_out
            else "Completed" if process.returncode == 0
            else "Failed"
        ),
        "Execution Time": round(execution_time, 3),
        "CPU Time": round(cpu_time, 4),
        "Average CPU Usage": round(average_cpu, 2),
        "Peak Memory (MB)": round(peak_memory, 2),
        "Output": stdout,
        "Errors": stderr
    }


if __name__ == "__main__":

    result = profile_program("sample.py")

    for key, value in result.items():
        print(f"{key}: {value}")
