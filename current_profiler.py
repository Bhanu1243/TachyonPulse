
import json
from pathlib import Path
from datetime import datetime

from execution_profiler import profile_program
from function_profiler import profile_functions


CURRENT_FILE = Path(__file__).parent / "current_profile.json"


def create_current_profile(program_path):

    program_path = Path(program_path).resolve()

    if not program_path.is_file():
        raise FileNotFoundError(
            f"Python file not found: {program_path}"
        )

    print("\nTachyonPulse - Current Profiler")
    print("=" * 50)

    print("\n[1/2] Collecting process performance metrics...")

    process_result = profile_program(program_path)

    if process_result["Status"] != "Completed":
        raise RuntimeError(
            "Program execution failed. Check the execution report."
        )

    print("\n[2/2] Collecting function performance metrics...")

    function_result = profile_functions(program_path)

    current = {
        "profile_type": "current",
        "program": program_path.name,
        "status": "completed",
        "created_at": datetime.now().isoformat(),

        "process_metrics": {
            "execution_time": process_result["Execution Time"],
            "cpu_time": process_result["CPU Time"],
            "average_cpu_usage": process_result["Average CPU Usage"],
            "peak_memory_mb": process_result["Peak Memory (MB)"]
        },

        "function_profile": {
            "function_count": function_result["Function Count"],
            "total_execution_time": function_result["Total Execution Time"],
            "functions": function_result["Functions"],
            "call_hierarchy": function_result["Call Hierarchy"]
        }
    }

    CURRENT_FILE.write_text(
        json.dumps(current, indent=4),
        encoding="utf-8"
    )

    print("\n" + "=" * 50)
    print("CURRENT PROFILE CREATED SUCCESSFULLY")
    print("=" * 50)

    print("Program:", current["program"])
    print(
        "Function Count:",
        current["function_profile"]["function_count"]
    )
    print(
        "Execution Time:",
        current["process_metrics"]["execution_time"], "sec"
    )
    print(
        "Peak Memory:",
        current["process_metrics"]["peak_memory_mb"], "MB"
    )
    print("Saved File:", CURRENT_FILE)

    return current


if __name__ == "__main__":

    sample_path = Path(__file__).parent / "sample.py"

    create_current_profile(sample_path)
