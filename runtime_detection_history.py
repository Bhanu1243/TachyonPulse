
import json
from pathlib import Path
from datetime import datetime

HISTORY_FILE = Path(__file__).with_name(
    "runtime_detection_history.json"
)


def load_history():
    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def save_detection(result):
    history = load_history()

    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "function": result.get("function", "Unknown"),
        "line": result.get("line", 0),
        "duration_ms": result.get("duration_ms", 0.0),
        "threshold_ms": result.get("threshold_ms", 50.0),
        "status": result.get("status", "No blocking detected")
    }

    history.append(record)

    # Keep the latest 500 records.
    history = history[-500:]

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    return record


def clear_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file, indent=4)
