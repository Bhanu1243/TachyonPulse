
import json
from pathlib import Path
from datetime import datetime

BASELINE_FILE = Path("baseline_profile.json")
CURRENT_FILE = Path("current_profile.json")
OUTPUT_FILE = Path("differential_flamegraph_data.json")


def load_profile(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def function_map(profile):
    result = {}

    for function in profile["function_profile"]["functions"]:
        key = (
            function["Function Name"],
            function["File"],
            function["Line"]
        )

        result[key] = function

    return result


def build_differential_data():
    baseline = load_profile(BASELINE_FILE)
    current = load_profile(CURRENT_FILE)

    if baseline["program"] != current["program"]:
        raise ValueError("Profiles belong to different programs.")

    old_functions = function_map(baseline)
    new_functions = function_map(current)

    all_keys = set(old_functions) | set(new_functions)

    functions = []

    for key in all_keys:
        old = old_functions.get(key, {})
        new = new_functions.get(key, {})

        old_time = old.get("Cumulative Time (sec)", 0)
        new_time = new.get("Cumulative Time (sec)", 0)

        difference = new_time - old_time

        if key not in old_functions:
            status = "new"
        elif key not in new_functions:
            status = "removed"
        elif difference < -0.000001:
            status = "faster"
        elif difference > 0.000001:
            status = "slower"
        else:
            status = "unchanged"

        percentage = (
            (difference / old_time) * 100
            if old_time != 0 else None
        )

        functions.append({
            "name": key[0],
            "file": key[1],
            "line": key[2],
            "baseline_time": round(old_time, 6),
            "current_time": round(new_time, 6),
            "difference": round(difference, 6),
            "percentage_change": (
                round(percentage, 2)
                if percentage is not None else None
            ),
            "baseline_calls": old.get("Calls", 0),
            "current_calls": new.get("Calls", 0),
            "status": status
        })

    functions.sort(
        key=lambda item: abs(item["difference"]),
        reverse=True
    )

    summary = {
        "total_functions": len(functions),
        "faster": sum(f["status"] == "faster" for f in functions),
        "slower": sum(f["status"] == "slower" for f in functions),
        "unchanged": sum(f["status"] == "unchanged" for f in functions),
        "new": sum(f["status"] == "new" for f in functions),
        "removed": sum(f["status"] == "removed" for f in functions)
    }

    report = {
        "report_type": "differential_flamegraph",
        "program": baseline["program"],
        "created_at": datetime.now().isoformat(),
        "summary": summary,
        "functions": functions
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nTachyonPulse - Differential Flamegraph")
    print("=" * 50)
    print("Program:", report["program"])
    print("Total functions:", summary["total_functions"])
    print("Faster functions:", summary["faster"])
    print("Slower functions:", summary["slower"])
    print("Unchanged functions:", summary["unchanged"])
    print("New functions:", summary["new"])
    print("Removed functions:", summary["removed"])
    print("\nReport generated:", OUTPUT_FILE.resolve())


if __name__ == "__main__":
    try:
        build_differential_data()
    except (FileNotFoundError, KeyError, ValueError,
            json.JSONDecodeError) as error:
        print("ERROR:", error)
