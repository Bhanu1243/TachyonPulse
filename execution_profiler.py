
import subprocess
import psutil
import time
import sys
import json
import csv
import tempfile

from pathlib import Path
from datetime import datetime


HISTORY_FILE = Path("execution_history.json")
REPORT_FILE = Path("execution_report.csv")


def save_history(result):

    history = []

    if HISTORY_FILE.exists():
        try:
            history = json.loads(
                HISTORY_FILE.read_text()
            )
        except (json.JSONDecodeError, OSError):
            history = []

    history.append(result)

    HISTORY_FILE.write_text(
        json.dumps(history, indent=4)
    )


def export_csv(result):

    file_exists = REPORT_FILE.exists()

    with open(REPORT_FILE, "a", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(result.keys())
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(result)


def profile_program(filename):

    script = Path(filename).resolve()

    if not script.is_file():
        raise FileNotFoundError("Python file not found")

    if script.suffix.lower() != ".py":
        raise ValueError("Only Python files are supported")

    start_time = time.perf_counter()

    cpu_readings = []
    peak_memory = 0.0
    cpu_time = 0.0

    with tempfile.TemporaryFile(mode="w+t") as output_file, \
         tempfile.TemporaryFile(mode="w+t") as error_file:

        process = subprocess.Popen(
            [sys.executable, "-u", str(script)],
            stdout=output_file,
            stderr=error_file
        )

        proc = psutil.Process(process.pid)

        while process.poll() is None:

            try:
                cpu = proc.cpu_percent(interval=None)
                cpu_readings.append(cpu)

                memory = (
                    proc.memory_info().rss
                    / (1024 * 1024)
                )

                peak_memory = max(
                    peak_memory,
                    memory
                )

                times = proc.cpu_times()

                cpu_time = times.user + times.system

            except psutil.NoSuchProcess:
                break

            time.sleep(0.05)

        return_code = process.wait()

        execution_time = (
            time.perf_counter() - start_time
        )

        output_file.seek(0)
        error_file.seek(0)

        stdout = output_file.read()
        stderr = error_file.read()

    average_cpu = (
        sum(cpu_readings) / len(cpu_readings)
        if cpu_readings else 0.0
    )

    status = (
        "Completed"
        if return_code == 0
        else "Failed"
    )

    result = {
        "Program": script.name,
        "PID": process.pid,
        "Status": status,
        "Execution Time": round(execution_time, 3),
        "CPU Time": round(cpu_time, 3),
        "Average CPU Usage": round(average_cpu, 2),
        "Peak Memory (MB)": round(peak_memory, 2),
        "Output": stdout,
        "Errors": stderr,
        "Return Code": return_code,
        "Timestamp": datetime.now().isoformat()
    }

    save_history(result)
    export_csv(result)

    print("\nTachyonPulse - Execution Profiler")
    print("=" * 40)

    for key, value in result.items():
        if key not in ("Output", "Errors"):
            print(f"{key}: {value}")

    print("\nProgram Output:")
    print(stdout)

    if stderr:
        print("\nProgram Errors:")
        print(stderr)

    return result


if __name__ == "__main__":
    profile_program("sample.py")
