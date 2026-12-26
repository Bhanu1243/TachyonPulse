
import asyncio
import time
import json
import logging
from datetime import datetime
from pathlib import Path

THRESHOLD_MS = 100
REPORT_FILE = Path("async_blocking_report.json")


class BlockingDetector:

    def __init__(self):
        self.events = []

    def detect(self, frame, duration_ms):

        if duration_ms < THRESHOLD_MS:
            return

        event = {
            "timestamp": datetime.now().isoformat(),
            "function": frame.f_code.co_name,
            "filename": frame.f_code.co_filename,
            "line_number": frame.f_lineno,
            "duration_ms": round(duration_ms, 2),
            "threshold_ms": THRESHOLD_MS,
            "status": "BLOCKING_DETECTED"
        }

        self.events.append(event)

        print(
            f"Blocking Function: {event['function']} | "
            f"Duration: {event['duration_ms']} ms"
        )


async def blocking_task(detector):

    print("Starting blocking task...")

    frame = __import__("sys")._getframe()

    start = time.perf_counter()

    time.sleep(0.2)

    duration = (time.perf_counter() - start) * 1000

    detector.detect(frame, duration)

    print("Blocking task completed.")


async def normal_task():

    await asyncio.sleep(0.1)

    print("Normal async task completed.")


async def main(detector):

    await blocking_task(detector)

    await normal_task()


def run_detector():

    detector = BlockingDetector()

    print("\nTachyonPulse - Function-Level Blocking Detector")
    print("=" * 55)

    asyncio.run(main(detector))

    report = {
        "project": "TachyonPulse",
        "module": "Function-Level Blocking Detector",
        "status": "completed",
        "threshold_ms": THRESHOLD_MS,
        "total_events": len(detector.events),
        "events": detector.events
    }

    REPORT_FILE.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print("\nDetection Summary")
    print("-" * 45)
    print("Total blocking events:", len(detector.events))
    print("Report saved:", REPORT_FILE)


if __name__ == "__main__":
    run_detector()
