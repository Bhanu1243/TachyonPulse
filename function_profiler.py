
import cProfile
import pstats
import io
import json
import csv
from pathlib import Path
from datetime import datetime


def build_call_hierarchy(stats, program_path):

    program_path = Path(program_path).resolve()
    project_functions = {}

    for key, values in stats.stats.items():

        filename, line, function_name = key
        path = Path(filename).resolve()

        if (
            path == program_path
            or program_path.parent in path.parents
        ) and not ({"venv", ".venv", "site-packages"} & set(path.parts)):

            project_functions[key] = values

    root_key = next(
        (
            key for key in project_functions
            if key[0] == str(program_path)
            and key[2] == "<module>"
        ),
        None
    )

    if root_key is None:
        return None

    def create_node(key, ancestors):

        filename, line, function_name = key
        values = project_functions[key]

        primitive_calls, total_calls, total_time, cumulative_time, callers = values

        node = {
            "name": function_name,
            "file": Path(filename).name,
            "line": line,
            "calls": total_calls,
            "value": round(total_time, 6),
            "cumulative_time": round(cumulative_time, 6),
            "children": []
        }

        if key in ancestors:
            return node

        next_ancestors = ancestors | {key}

        child_keys = []

        for child_key, child_values in project_functions.items():

            child_callers = child_values[4]

            if key in child_callers:
                child_keys.append(child_key)

        child_keys.sort(
            key=lambda child: project_functions[child][3],
            reverse=True
        )

        for child_key in child_keys:

            if child_key not in next_ancestors:
                node["children"].append(
                    create_node(child_key, next_ancestors)
                )

        return node

    return create_node(root_key, set())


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

    # Build function call hierarchy
    call_hierarchy = build_call_hierarchy(
        stats,
        program_path
    )

    function_results = []

    for (filename, line, function_name), values in stats.stats.items():

        primitive_calls, total_calls, total_time, cumulative_time, _ = values

        path = Path(filename).resolve()

        if (
            path != program_path
            and program_path.parent not in path.parents
        ) or {"venv", ".venv", "site-packages"} & set(path.parts):
            continue

        function_results.append({
            "Function Name": function_name,
            "File": path.name,
            "Line": line,
            "Calls": total_calls,
            "Total Time (sec)": round(total_time, 6),
            "Cumulative Time (sec)": round(cumulative_time, 6)
        })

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
        "Functions": function_results,
        "Call Hierarchy": call_hierarchy
    }

    return report


def export_function_report(report):

    project_folder = Path(__file__).parent

    csv_path = project_folder / "function_profile_report.csv"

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

    hierarchy_path = project_folder / "function_call_hierarchy.json"

    with open(hierarchy_path, "w", encoding="utf-8") as file:
        json.dump(
            report["Call Hierarchy"],
            file,
            indent=4
        )

    print("Call hierarchy saved:", hierarchy_path)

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
