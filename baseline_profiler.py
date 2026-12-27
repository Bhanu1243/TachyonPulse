
import json
from pathlib import Path
from datetime import datetime

from execution_profiler import profile_program
from function_profiler import profile_functions


BASELINE_FILE = Path(__file__).parent / "baseline_profile.json"


def create_baseline(program_path):

    program_path = Path(program_path).resolve()

    if not program_path.is_file():
        raise FileNotFoundError(
            f"Python file not found: {program_path}"
        )

    print("\nTachyonPulse - Baseline Profiler")
    print("=" * 50)

    print("\n[1/2] Collecting process performance metrics...")

    process_result = profile_program(program_path)

    print("\n[2/2] Collecting function performance metrics...")

    function_result = profile_functions(program_path)

    baseline = {
        "profile_type": "baseline",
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

    BASELINE_FILE.write_text(
        json.dumps(baseline, indent=4),
        encoding="utf-8"
    )

    print("\n" + "=" * 50)
    print("BASELINE PROFILE CREATED SUCCESSFULLY")
    print("=" * 50)

    print("Program:", baseline["program"])
    print("Function Count:",
          baseline["function_profile"]["function_count"])
    print("Execution Time:",
          baseline["process_metrics"]["execution_time"], "sec")
    print("Peak Memory:",
          baseline["process_metrics"]["peak_memory_mb"], "MB")
    print("Saved File:", BASELINE_FILE)

    return baseline


if __name__ == "__main__":

    sample_path = Path(__file__).parent / "sample.py"

    create_baseline(sample_path)

