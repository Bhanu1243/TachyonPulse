
import cProfile
import pstats
import io
import csv
from pathlib import Path
from datetime import datetime


def profile_functions(program_path):

    program_path = Path(program_path).resolve()

    if not program_path.is_file():
        raise FileNotFoundError(
            f"Python file not found: {program_path}"
        )

    if program_path.suffix.lower() != ".py":
        raise ValueError("Only Python files are supported.")

    profiler = cProfile.Profile()
    output = io.StringIO()

    namespace = {
        "__name__": "__main__",
        "__file__": str(program_path)
    }

    start_time = datetime.now()

    try:
        profiler.enable()

        with open(program_path, "r", encoding="utf-8") as file:
            code = compile(file.read(), str(program_path), "exec")

        exec(code, namespace)

    finally:
        profiler.disable()

    stats = pstats.Stats(profiler, stream=output)

    function_results = []

    for (filename, line, function_name), values in stats.stats.items():

        primitive_calls, total_calls, total_time, cumulative_time, _ = values

        path = Path(filename)

        # Include only project files
        if (
            not path.is_absolute()
            or program_path.parent not in path.parents
            or {"venv", ".venv", "site-packages"} & set(path.parts)
        ):
            continue

        function_results.append({
            "Function Name": function_name,
            "File": path.name,
            "Line": line,
            "Calls": total_calls,
            "Total Time (sec)": round(total_time, 6),
            "Cumulative Time (sec)": round(cumulative_time, 6)
        })

    # Sort by cumulative execution time
    function_results.sort(
        key=lambda item: item["Cumulative Time (sec)"],
        reverse=True
    )

    report = {
        "Program": program_path.name,
        "Status": "Completed",
        "Function Count": len(function_results),
        "Total Execution Time": round(stats.total_tt, 6),
        "Timestamp": start_time.strftime("%Y-%m-%d %H:%M:%S"),
        "Functions": function_results
    }

    return report


def export_function_report(report):

    csv_path = Path(__file__).parent / "function_profile_report.csv"

    functions = report["Functions"]

    fieldnames = [
        "Function Name",
        "File",
        "Line",
        "Calls",
        "Total Time (sec)",
        "Cumulative Time (sec)"
    ]

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(functions)

    return csv_path


if __name__ == "__main__":

    sample_path = Path(__file__).parent / "sample.py"

    result = profile_functions(sample_path)

    print("\nTachyonPulse - Function Profiler")
    print("=" * 55)

    print("Program:", result["Program"])
    print("Status:", result["Status"])
    print("Function Count:", result["Function Count"])

    print("\nFunction Performance Report")
    print("-" * 75)

    for function in result["Functions"]:

        print(
            f'{function["Function Name"]:<20}'
            f'{function["Calls"]:<10}'
            f'{function["Total Time (sec)"]:<15}'
            f'{function["Cumulative Time (sec)"]:.6f} sec'
        )

    print("\nTotal Execution Time:",
          result["Total Execution Time"], "sec")

    csv_file = export_function_report(result)

    print("\nFunction report exported successfully!")
    print("CSV File:", csv_file)
