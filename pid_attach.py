
import psutil
import json
import time
from datetime import datetime


def get_python_processes():
    """Find currently running Python processes."""
    processes = []

    for proc in psutil.process_iter(
        ["pid", "name", "cmdline", "status"]
    ):
        try:
            name = proc.info["name"] or ""

            if "python" in name.lower():
                processes.append({
                    "pid": proc.info["pid"],
                    "name": name,
                    "status": proc.info["status"],
                    "command": " ".join(
                        proc.info["cmdline"] or []
                    )
                })

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            continue

    return processes


def inspect_process(pid):
    """Inspect and validate a Python process."""
    try:
        process = psutil.Process(pid)

        if not process.is_running():
            return None

        if "python" not in process.name().lower():
            print("Selected process is not a Python process.")
            return None

        return {
            "pid": process.pid,
            "name": process.name(),
            "created": process.create_time(),
            "memory_mb": round(
                process.memory_info().rss / (1024 * 1024), 2
            ),
            "threads": process.num_threads()
        }

    except (
        psutil.NoSuchProcess,
        psutil.AccessDenied
    ) as error:
        print(f"Process inspection failed: {error}")
        return None


def monitor_process(pid, duration=30, interval=1):
    """Continuously monitor a selected running process."""

    try:
        process = psutil.Process(pid)
        original_create_time = process.create_time()

        # Initialize CPU measurement
        process.cpu_percent(interval=None)

        history = []

        print("\nTachyonPulse - Live PID Monitoring")
        print("=" * 55)
        print(f"Target PID: {pid}")
        print(f"Duration: {duration} seconds")
        print("\nMonitoring started...\n")

        start_time = time.time()

        while time.time() - start_time < duration:

            if not process.is_running():
                print("Target process has stopped.")
                break

            # Protect against PID reuse
            if process.create_time() != original_create_time:
                print("PID now belongs to a different process.")
                break

            try:
                cpu = process.cpu_percent(interval=None)

                memory = round(
                    process.memory_info().rss / (1024 * 1024), 2
                )

                threads = process.num_threads()

                reading = {
                    "timestamp": datetime.now().isoformat(),
                    "pid": pid,
                    "cpu_percent": cpu,
                    "memory_mb": memory,
                    "threads": threads
                }

                history.append(reading)

                print(
                    f"CPU: {cpu:6.2f}% | "
                    f"Memory: {memory:8.2f} MB | "
                    f"Threads: {threads}"
                )

                time.sleep(interval)

            except psutil.NoSuchProcess:
                print("Target process terminated.")
                break

            except psutil.AccessDenied:
                print("Access denied while collecting metrics.")
                break

        if history:
            report = {
                "project": "TachyonPulse",
                "module": "PID Attachment Engine",
                "status": "completed",
                "pid": pid,
                "total_readings": len(history),
                "monitoring_data": history
            }

            with open(
                "pid_monitor_history.json",
                "w"
            ) as file:
                json.dump(report, file, indent=4)

            print("\nMonitoring completed.")
            print(f"Total readings: {len(history)}")
            print("Report saved: pid_monitor_history.json")

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

    except (
        psutil.NoSuchProcess,
        psutil.AccessDenied
    ) as error:
        print(f"Monitoring error: {error}")


def main():

    print("\nTachyonPulse - PID Attachment Engine")
    print("=" * 50)

    processes = get_python_processes()

    if not processes:
        print("No Python processes found.")
        return

    print("\nRunning Python Processes:")

    for process in processes:
        print(
            f"PID: {process['pid']} | "
            f"Name: {process['name']} | "
            f"Status: {process['status']}"
        )

    try:
        pid = int(input("\nEnter Python Process PID: "))
    except ValueError:
        print("Invalid PID.")
        return

    result = inspect_process(pid)

    if result is None:
        return

    print("\nProcess Inspection Result:")
    print(json.dumps(result, indent=4))

    print("\nProcess validation successful.")
    print("Live monitoring is ready.")

    try:
        duration = int(
            input("\nEnter monitoring duration (seconds): ")
        )

        if duration <= 0:
            print("Duration must be positive.")
            return

    except ValueError:
        print("Invalid duration.")
        return

    monitor_process(pid, duration)


if __name__ == "__main__":
    main()
