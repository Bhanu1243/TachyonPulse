
import asyncio
import time
import json
from datetime import datetime

THRESHOLD_MS = 50

blocking_events = []


def record_blocking_event(duration_ms, function_name):

    event = {
        "function": function_name,
        "duration_ms": round(duration_ms, 2),
        "threshold_ms": THRESHOLD_MS,
        "timestamp": datetime.now().isoformat(),
        "status": "BLOCKING DETECTED"
    }

    blocking_events.append(event)

    print("\n⚠️ EVENT LOOP BLOCKING DETECTED")
    print("Function:", function_name)
    print("Duration:", round(duration_ms, 2), "ms")
    print("Threshold:", THRESHOLD_MS, "ms")


async def monitor_event_loop():

    loop = asyncio.get_running_loop()

    expected_time = loop.time() + 0.01

    while True:

        await asyncio.sleep(0.01)

        actual_time = loop.time()

        delay_ms = (actual_time - expected_time) * 1000

        if delay_ms > THRESHOLD_MS:
            record_blocking_event(
                delay_ms,
                "Event Loop Delay"
            )

        expected_time = actual_time + 0.01


def blocking_operation():

    print("\nRunning blocking operation...")

    time.sleep(0.2)

    print("Blocking operation completed.")


async def main():

    print("TachyonPulse Event-Loop Blocker Detector")
    print("=" * 45)

    monitor_task = asyncio.create_task(
        monitor_event_loop()
    )

    await asyncio.sleep(0.1)

    start = time.perf_counter()

    blocking_operation()

    end = time.perf_counter()

    duration_ms = (end - start) * 1000

    if duration_ms > THRESHOLD_MS:
        record_blocking_event(
            duration_ms,
            "blocking_operation"
        )

    monitor_task.cancel()

    try:
        await monitor_task
    except asyncio.CancelledError:
        pass

    with open(
        "event_loop_blocker_report.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            blocking_events,
            file,
            indent=4
        )

    print("\nTotal Blocking Events:", len(blocking_events))
    print("Report saved: event_loop_blocker_report.json")


if __name__ == "__main__":
    asyncio.run(main())
