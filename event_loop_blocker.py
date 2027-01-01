import asyncio
import time
import json
from datetime import datetime
from pathlib import Path

THRESHOLD_MS = 50
REPORT_PATH = Path(__file__).resolve().parent / "event_loop_blocker_report.json"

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

    print("\nEVENT LOOP BLOCKING DETECTED")
    print("Function:", function_name)
    print("Duration:", round(duration_ms, 2), "ms")
    print("Threshold:", THRESHOLD_MS, "ms")


async def monitor_event_loop():
    loop = asyncio.get_running_loop()
    expected_time = loop.time() + 0.01

    while True:
        await asyncio.sleep(0.01)

        actual_time = loop.time()
        delay_ms = max(0, (actual_time - expected_time) * 1000)

        if delay_ms > THRESHOLD_MS:
            record_blocking_event(
                delay_ms,
                "Event Loop Delay"
            )

        expected_time = loop.time() + 0.01


def blocking_operation():
    print("\nRunning blocking operation...")
    time.sleep(0.2)
    print("Blocking operation completed.")


async def main():
    print("TachyonPulse Event-Loop Blocker Detector")
    print("=" * 45)

    blocking_events.clear()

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

    # Allow the event-loop monitor to resume and record the delay.
    await asyncio.sleep(0.05)

    monitor_task.cancel()

    try:
        await monitor_task
    except asyncio.CancelledError:
        pass

    REPORT_PATH.write_text(
        json.dumps(blocking_events, indent=4),
        encoding="utf-8"
    )

    print("\nTotal Blocking Events:", len(blocking_events))
    print("Report saved:", REPORT_PATH.name)


if __name__ == "__main__":
    asyncio.run(main())
