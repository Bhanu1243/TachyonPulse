import json
from pathlib import Path

FILES = {
    "Baseline Profile": "baseline_profile.json",
    "Current Profile": "current_profile.json",
    "Performance Comparison": "performance_comparison.json",
    "Differential Flamegraph": "differential_flamegraph_data.json",
    "Regression Analysis": "regression_analysis.json",
}

def load_json(filename):
    path = Path(filename)

    if not path.exists():
        raise FileNotFoundError(f"{filename} not found")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)

def validate():
    print("\nTachyonPulse - Report Validation")
    print("=" * 55)

    results = []

    for name, filename in FILES.items():
        try:
            data = load_json(filename)

            if not isinstance(data, dict):
                raise ValueError("Root JSON must be an object")

            required = ["program", "created_at"]
            missing = [key for key in required if key not in data]

            if missing:
                raise ValueError(f"Missing fields: {missing}")

            if name in ["Baseline Profile", "Current Profile"]:
                profile = data.get("function_profile", {})
                count = profile.get("function_count", 0)
                actual = len(profile.get("functions", []))

                if count != actual:
                    raise ValueError(
                        f"Function count mismatch: declared={count}, actual={actual}"
                    )

            elif name == "Performance Comparison":
                count = len(data.get("function_comparison", []))
                print(f"  Compared functions: {count}")

            elif name == "Differential Flamegraph":
                summary = data.get("summary", {})
                count = len(data.get("functions", []))

                if summary.get("total_functions") != count:
                    raise ValueError("Differential function count mismatch")

                print(f"  Faster: {summary.get('faster', 0)}")
                print(f"  Slower: {summary.get('slower', 0)}")
                print(f"  Unchanged: {summary.get('unchanged', 0)}")

            elif name == "Regression Analysis":
                analysis = data.get("function_analysis", {})
                print(f"  Significant regressions: {analysis.get('significant_regressions', 0)}")
                print(f"  Significant improvements: {analysis.get('significant_improvements', 0)}")

            results.append((name, "PASS"))
            print(f"[PASS] {name}")

        except Exception as error:
            results.append((name, "FAIL"))
            print(f"[FAIL] {name}: {error}")

    print("\n" + "=" * 55)
    passed = sum(status == "PASS" for _, status in results)
    failed = len(results) - passed

    print(f"Validation Results: {passed}/{len(results)} passed")
    print(f"Failed: {failed}")

    if failed == 0:
        print("\nALL REPORTS VALIDATED SUCCESSFULLY!")
    else:
        print("\nSome reports need correction.")

if __name__ == "__main__":
    validate()
