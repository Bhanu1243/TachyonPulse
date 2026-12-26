
import sys
import time
import json
import threading
from datetime import datetime
from pathlib import Path

import psutil


HISTORY_FILE = Path("external_blocking_history.json")


def detect_blocking(pid, duration=15, interval=0.05,
                    threshold_ms=100):

    try:
        process = psutil.Process(pid)

        if not process.is_running():
            print("Target process is not running.")
            return

        if "python" not in process.name().lower():
            print("Target is not a Python process.")
            return

        original_create_time = process.create_time()

        history = []
        start_time = time.monotonic()

        print("\nTachyonPulse - External Blocking Detector")
        print("=" * 55)
        print(f"Target PID: {pid}")
        print(f"Monitoring duration: {duration}s")
        print("Monitoring started...\n")

        while time.monotonic() - start_time < duration:

            if not process.is_running():
                print("Target process stopped.")
                break

            if process.create_time() != original_create_time:
                print("PID identity changed. Stopping.")
                break

            try:
                cpu_before = process.cpu_times()
                sample_start = time.monotonic()

                time.sleep(interval)

                elapsed = (
                    time.monotonic() - sample_start
                ) * 1000

                cpu_after = process.cpu_times()

                cpu_delta = (
                    (cpu_after.user - cpu_before.user)
                    + (cpu_after.system - cpu_before.system)
                ) * 1000

                event = {
                    "timestamp": datetime.now().isoformat(),
                    "pid": pid,
                    "observed_interval_ms": round(elapsed, 2),
                    "cpu_time_ms": round(cpu_delta, 2),
                    "threshold_ms": threshold_ms
                }

                # This records slow observation intervals,
                # not proof of a blocking function call.
                if elapsed >= threshold_ms:
                    event["status"] = "SLOW_INTERVAL"
                    history.append(event)

                    print(
                        f"Slow interval observed: "
                        f"{elapsed:.2f} ms"
                    )

            except psutil.AccessDenied:
                print("Access denied.")
                break

            except psutil.NoSuchProcess:
                print("Target process terminated.")
                break

        report = {
            "project": "TachyonPulse",
            "module": "External Runtime Detector",
            "pid": pid,
            "status": "completed",
            "detection_method": "Process interval monitoring",
            "events": history,
            "total_events": len(history)
        }

        HISTORY_FILE.write_text(
            json.dumps(report, indent=4),
            encoding="utf-8"
        )

        print("\nAnalysis completed.")
        print(f"Slow intervals: {len(history)}")
        print(f"Report saved: {HISTORY_FILE}")

    except (psutil.NoSuchProcess,
            psutil.AccessDenied) as error:
        print(f"Process error: {error}")


if __name__ == "__main__":

    try:
        target_pid = int(input("Enter Target Python PID: "))
        detect_blocking(target_pid)

    except ValueError:
        print("Invalid PID.")
