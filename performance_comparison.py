
import json
from pathlib import Path
from datetime import datetime


BASELINE_FILE = Path("baseline_profile.json")
CURRENT_FILE = Path("current_profile.json")
OUTPUT_FILE = Path("performance_comparison.json")


def load_profile(filename):
    if not filename.exists():
        raise FileNotFoundError(f"Missing file: {filename}")

    with filename.open("r", encoding="utf-8") as file:
        return json.load(file)


def calculate_difference(baseline, current):
    difference = current - baseline

    if baseline == 0:
        percentage = None
    else:
        percentage = (difference / baseline) * 100

    return {
        "baseline": baseline,
        "current": current,
        "difference": round(difference, 6),
        "percentage_change": (
            round(percentage, 2) if percentage is not None else None
        )
    }


def compare_profiles():
    print("\nTachyonPulse - Performance Comparison")
    print("=" * 55)

    baseline = load_profile(BASELINE_FILE)
    current = load_profile(CURRENT_FILE)

    if baseline.get("program") != current.get("program"):
        raise ValueError("Baseline and current programs do not match.")

    base_metrics = baseline["process_metrics"]
    curr_metrics = current["process_metrics"]

    metrics = [
        "execution_time",
        "cpu_time",
        "average_cpu_usage",
        "peak_memory_mb"
    ]

    comparison = {}

    print("\nPROCESS PERFORMANCE")
    print("-" * 55)

    for metric in metrics:
        result = calculate_difference(
            base_metrics[metric],
            curr_metrics[metric]
        )

        comparison[metric] = result

        print(f"\n{metric}")
        print(f"Baseline : {result['baseline']}")
        print(f"Current  : {result['current']}")
        print(f"Difference: {result['difference']}")
        print(f"Change   : {result['percentage_change']}%")

    base_functions = baseline["function_profile"]["functions"]
    curr_functions = current["function_profile"]["functions"]

    base_map = {
        f["Function Name"]: f for f in base_functions
    }
    curr_map = {
        f["Function Name"]: f for f in curr_functions
    }

    function_comparison = []

    for name in sorted(set(base_map) | set(curr_map)):
        old = base_map.get(name, {})
        new = curr_map.get(name, {})

        function_comparison.append({
            "function_name": name,
            "baseline_calls": old.get("Calls", 0),
            "current_calls": new.get("Calls", 0),
            "baseline_cumulative_time": old.get(
                "Cumulative Time (sec)", 0
            ),
            "current_cumulative_time": new.get(
                "Cumulative Time (sec)", 0
            )
        })

    report = {
        "report_type": "baseline_vs_current",
        "program": baseline["program"],
        "created_at": datetime.now().isoformat(),
        "baseline_file": str(BASELINE_FILE),
        "current_file": str(CURRENT_FILE),
        "process_comparison": comparison,
        "function_count": {
            "baseline": baseline["function_profile"]["function_count"],
            "current": current["function_profile"]["function_count"]
        },
        "function_comparison": function_comparison
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n" + "=" * 55)
    print("PERFORMANCE COMPARISON COMPLETED")
    print("=" * 55)
    print(f"Program: {baseline['program']}")
    print(f"Function count: {report['function_count']}")
    print(f"Report saved: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    try:
        compare_profiles()
    except (FileNotFoundError, KeyError, ValueError, json.JSONDecodeError) as error:
        print(f"\nERROR: {error}")
