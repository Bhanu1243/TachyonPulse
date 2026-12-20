
import asyncio
import time
import json
import os
from datetime import datetime

HISTORY_FILE = "async_history.json"


# Monitor individual async tasks
async def monitor_task(name, delay, task_history):

    start_time = time.perf_counter()

    task_info = {
        "Task Name": name,
        "Status": "Running",
        "Execution Time": 0.0,
        "Timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }

    task_history.append(task_info)

    try:
        await asyncio.sleep(delay)

        execution_time = time.perf_counter() - start_time

        task_info["Status"] = "Completed"
        task_info["Execution Time"] = round(
            execution_time, 3
        )

    except Exception as error:

        task_info["Status"] = "Failed"
        task_info["Error"] = str(error)

    return task_info


# Run multiple asynchronous tasks
async def run_async_monitor():

    task_history = []

    tasks = [
        asyncio.create_task(
            monitor_task("Task 1", 2, task_history)
        ),
        asyncio.create_task(
            monitor_task("Task 2", 3, task_history)
        ),
        asyncio.create_task(
            monitor_task("Task 3", 1, task_history)
        )
    ]

    await asyncio.gather(*tasks)

    return task_history


# Save task history
def save_history(results):

    old_history = load_history()

    old_history.extend(results)

    with open(HISTORY_FILE, "w") as file:
        json.dump(old_history, file, indent=4)


# Load task history
def load_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


# Clear task history
def clear_history():

    with open(HISTORY_FILE, "w") as file:
        json.dump([], file)


# Standalone execution
if __name__ == "__main__":

    results = asyncio.run(run_async_monitor())

    save_history(results)

    print("\nTachyonPulse - Async Task Monitoring")
    print("---------------------------------------------")

    for task in results:

        print(f"\nTask Name: {task['Task Name']}")
        print(f"Status: {task['Status']}")

        print(
            f"Execution Time: "
            f"{task['Execution Time']:.2f} seconds"
        )

    print("\nAll async tasks finished!")
    print("Async history saved successfully!")

