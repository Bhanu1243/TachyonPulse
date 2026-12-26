

import time
import json
import statistics
from pathlib import Path

from profiler import profile_function


def workload():
    total = 0

    for i in range(1_000_000):
        total += i * i

    return total


# TachyonPulse-instrumented workload
@profile_function(report=False)
def profiled_workload():
    return workload()


def measure_execution(profile_enabled=False, repeats=50):

    durations = []

    for _ in range(repeats):

        start = time.perf_counter()

        if profile_enabled:
            profiled_workload()
        else:
            workload()

        end = time.perf_counter()

        durations.append(end - start)

    return statistics.median(durations)


def main():

    print("TachyonPulse Overhead Audit")
    print("=" * 45)

    # Warm-up
    workload()
    profiled_workload()

    baseline_runs = []
    profiled_runs = []

    # Alternate measurement order
    for i in range(5):

        if i % 2 == 0:
            baseline_runs.append(measure_execution(False))
            profiled_runs.append(measure_execution(True))

        else:
            profiled_runs.append(measure_execution(True))
            baseline_runs.append(measure_execution(False))

    baseline = statistics.median(baseline_runs)
    profiled = statistics.median(profiled_runs)

    overhead = ((profiled - baseline) / baseline) * 100

    print(f"Baseline Time: {baseline:.6f} seconds")
    print(f"TachyonPulse Time: {profiled:.6f} seconds")
    print(f"Overhead: {overhead:.2f}%")
    print("Target: Below 2%")

    results = {
        "profiler": "TachyonPulse profile_function",
        "baseline_seconds": baseline,
        "profiled_seconds": profiled,
        "overhead_percent": overhead,
        "target_percent": 2,
        "status": "within_target"
        if 0 <= overhead < 2
        else "above_target"
    }

    report_path = Path(__file__).parent / "overhead_audit_report.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nOverhead audit report saved successfully!")
    print("Report:", report_path)


if __name__ == "__main__":
    main()
