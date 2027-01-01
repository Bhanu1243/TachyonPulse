import argparse
import json
import subprocess
import time
from datetime import datetime
from pathlib import Path

import psutil


BASE_DIR = Path(__file__).resolve().parent
SNAPSHOT_DIR = BASE_DIR / "snapshots"


def collect_snapshot(pid):
    snapshot = {
        "project": "TachyonPulse",
        "timestamp": datetime.now().isoformat(),
        "pid": pid,
        "status": "starting",
        "process": {},
        "threads": [],
        "stack_dump": "",
        "stack_capture": {
            "tool": "py-spy",
            "status": "not_attempted"
        },
        "errors": []
    }

    try:
        process = psutil.Process(pid)

        snapshot["process"] = {
            "name": process.name(),
            "status": process.status(),
            "cpu_percent": process.cpu_percent(interval=0.2),
            "memory_mb": round(
                process.memory_info().rss / (1024 * 1024), 2
            ),
            "thread_count": process.num_threads(),
            "created": process.create_time()
        }

        for thread in process.threads():
            snapshot["threads"].append({
                "thread_id": thread.id,
                "user_time": thread.user_time,
                "system_time": thread.system_time
            })

        snapshot["status"] = "captured"

        try:
            result = subprocess.run(
                ["py-spy", "dump", "--pid", str(pid)],
                capture_output=True,
                text=True,
                timeout=15
            )

            snapshot["stack_dump"] = result.stdout

            if result.returncode == 0 and result.stdout.strip():
                snapshot["stack_capture"]["status"] = "captured"
            else:
                snapshot["stack_capture"]["status"] = "failed"
                snapshot["errors"].append(
                    result.stderr.strip() or
                    "py-spy did not return a stack trace"
                )

        except subprocess.TimeoutExpired:
            snapshot["stack_capture"]["status"] = "timeout"
            snapshot["errors"].append("py-spy timed out")

        except FileNotFoundError:
            snapshot["stack_capture"]["status"] = "unavailable"
            snapshot["errors"].append("py-spy command not found")

        except Exception as error:
            snapshot["stack_capture"]["status"] = "failed"
            snapshot["errors"].append(str(error))

    except psutil.NoSuchProcess:
        snapshot["status"] = "process_terminated"

    except psutil.AccessDenied:
        snapshot["status"] = "access_denied"

    except Exception as error:
        snapshot["status"] = "error"
        snapshot["errors"].append(str(error))

    SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)

    filename = (
        f"snapshot_{pid}_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}.json"
    )

    output = SNAPSHOT_DIR / filename
    output.write_text(
        json.dumps(snapshot, indent=4),
        encoding="utf-8"
    )

    print(f"Snapshot saved: {output}")
    print(f"Snapshot status: {snapshot['status']}")
    print(
        "Stack capture: "
        f"{snapshot['stack_capture']['status']}"
    )

    return snapshot


def monitor_heartbeat(pid, heartbeat_file, timeout, interval):
    heartbeat = Path(heartbeat_file)

    print("TachyonPulse Hung-Process Monitor")
    print(f"Target PID: {pid}")
    print(f"Heartbeat timeout: {timeout} seconds")
    print("Monitoring started. Press Ctrl+C to stop.")

    alert_active = False

    try:
        while True:
            try:
                process = psutil.Process(pid)

                if not process.is_running():
                    print("Target process stopped.")
                    collect_snapshot(pid)
                    break

                if not heartbeat.exists():
                    print("Waiting for heartbeat file...")
                    time.sleep(interval)
                    continue

                age = time.time() - heartbeat.stat().st_mtime

                if age > timeout:
                    if not alert_active:
                        print(
                            f"HUNG ALERT: heartbeat stale "
                            f"for {age:.1f} seconds"
                        )

                        collect_snapshot(pid)
                        alert_active = True

                else:
                    if alert_active:
                        print("Heartbeat recovered.")

                    alert_active = False

                    print(
                        f"PID {pid} | "
                        f"Heartbeat age: {age:.2f}s | Healthy"
                    )

            except psutil.NoSuchProcess:
                print("Target process no longer exists.")
                break

            except psutil.AccessDenied:
                print("Access denied while checking target process.")
                break

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="TachyonPulse Hung-Process Snapshot Engine"
    )

    parser.add_argument("--pid", type=int, required=True)
    parser.add_argument("--heartbeat", required=True)
    parser.add_argument("--timeout", type=float, default=10)
    parser.add_argument("--interval", type=float, default=2)

    args = parser.parse_args()

    if args.timeout <= 0 or args.interval <= 0:
        parser.error("Timeout and interval must be positive.")

    monitor_heartbeat(
        args.pid,
        args.heartbeat,
        args.timeout,
        args.interval
    )
