
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent

COMPARISON_FILE = BASE_DIR / "performance_comparison.json"
DIFFERENTIAL_FILE = BASE_DIR / "differential_flamegraph_data.json"
OUTPUT_FILE = BASE_DIR / "regression_analysis.json"

REGRESSION_THRESHOLD_PERCENT = 5.0
MIN_FUNCTION_DIFFERENCE_SECONDS = 0.001


def load_json(path):
    if not path.exists():
        raise FileNotFoundError(f"Required report not found: {path.name}")

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def analyze():
    comparison = load_json(COMPARISON_FILE)
    differential = load_json(DIFFERENTIAL_FILE)

    metrics = comparison["process_comparison"]
    execution = metrics["execution_time"]
    memory = metrics["peak_memory_mb"]

    execution_change = execution.get("percentage_change")
    memory_change = memory.get("percentage_change")

    # Overall status is based primarily on process execution time.
    if execution_change is None:
        process_status = "unknown"
    elif execution_change <= -REGRESSION_THRESHOLD_PERCENT:
        process_status = "improved"
    elif execution_change >= REGRESSION_THRESHOLD_PERCENT:
        process_status = "regressed"
    else:
        process_status = "stable"

    memory_status = "unknown"
    if memory_change is not None:
        if memory_change >= REGRESSION_THRESHOLD_PERCENT:
            memory_status = "regressed"
        elif memory_change <= -REGRESSION_THRESHOLD_PERCENT:
            memory_status = "improved"
        else:
            memory_status = "stable"

    functions = differential.get("functions", [])

    significant_regressions = [
        item for item in functions
        if item.get("status") == "slower"
        and item.get("percentage_change") is not None
        and item["percentage_change"] >= REGRESSION_THRESHOLD_PERCENT
        and item.get("difference", 0) >= MIN_FUNCTION_DIFFERENCE_SECONDS
    ]

    significant_improvements = [
        item for item in functions
        if item.get("status") == "faster"
        and item.get("difference", 0) <= -MIN_FUNCTION_DIFFERENCE_SECONDS
    ]

    significant_regressions.sort(
        key=lambda item: item.get("difference", 0),
        reverse=True
    )

    report = {
        "report_type": "performance_regression_analysis",
        "program": comparison.get("program", "unknown"),
        "created_at": datetime.now().isoformat(),
        "thresholds": {
            "regression_percent": REGRESSION_THRESHOLD_PERCENT,
            "minimum_function_difference_seconds":
                MIN_FUNCTION_DIFFERENCE_SECONDS
        },
        "process_analysis": {
            "status": process_status,
            "execution_time": execution,
            "peak_memory": memory,
            "memory_status": memory_status
        },
        "function_analysis": {
            "total_functions": len(functions),
            "significant_regressions": len(significant_regressions),
            "significant_improvements": len(significant_improvements),
            "top_regressions": significant_regressions[:5]
        },
        "interpretation": (
            "Process-level performance improved."
            if process_status == "improved"
            else "Process-level performance regressed."
            if process_status == "regressed"
            else "Process-level performance is stable or inconclusive."
            if process_status == "stable"
            else "Process-level performance could not be determined."
        ),
        "note": (
            "Function cumulative times can include child execution time. "
            "Function-level regressions are diagnostic indicators and "
            "should not be added together or treated as overall runtime."
        )
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nTachyonPulse - Performance Regression Analyzer")
    print("=" * 50)
    print("Program:", report["program"])
    print("Process Status:", process_status)
    print("Execution Change:", execution_change, "%")
    print("Memory Status:", memory_status)
    print("Significant Function Regressions:",
          len(significant_regressions))
    print("Significant Function Improvements:",
          len(significant_improvements))
    print("Report saved:", OUTPUT_FILE)


if __name__ == "__main__":
    try:
        analyze()
    except (FileNotFoundError, KeyError, ValueError, TypeError) as error:
        print("Analysis failed:", error)
