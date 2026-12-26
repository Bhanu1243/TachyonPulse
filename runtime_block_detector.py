
import sys
import time
import inspect
import threading
import asyncio


THRESHOLD_MS = 50.0

active_calls = {}
detected_calls = []


def find_async_function(frame):
    """Find whether the current call belongs to an async function."""
    current = frame

    while current:
        if current.f_code.co_flags & inspect.CO_COROUTINE:
            return current.f_code.co_name

        current = current.f_back

    return None


def profiler(frame, event, arg):
    """Measure time spent in time.sleep inside async functions."""

    key = (threading.get_ident(), id(frame))

    if event == "c_call" and arg is time.sleep:
        async_function = find_async_function(frame)

        if async_function:
            active_calls[key] = {
                "start": time.perf_counter(),
                "function": async_function,
                "line": frame.f_lineno
            }

    elif event in ("c_return", "c_exception") and arg is time.sleep:
        call = active_calls.pop(key, None)

        if call and event == "c_return":
            duration_ms = (
                time.perf_counter() - call["start"]
            ) * 1000

            if duration_ms >= THRESHOLD_MS:
                detected_calls.append({
                    "function": call["function"],
                    "line": call["line"],
                    "duration_ms": round(duration_ms, 2),
                    "threshold_ms": THRESHOLD_MS
                })


async def blocking_task():
    print("Running blocking operation...")
    time.sleep(0.2)


async def normal_task():
    print("Running normal async operation...")
    await asyncio.sleep(0.1)


async def main():
    await blocking_task()
    await normal_task()


def run_detector():
    print("\nTachyonPulse - Runtime Blocking Detector")
    print("=" * 55)

    sys.setprofile(profiler)

    try:
        asyncio.run(main())
    finally:
        sys.setprofile(None)

    print("\nRuntime Analysis Results")
    print("-" * 55)

    if detected_calls:
        for item in detected_calls:
            print("Status       : BLOCKING DETECTED")
            print(f"Function     : {item['function']}")
            print(f"Line         : {item['line']}")
            print(f"Duration     : {item['duration_ms']} ms")
            print(f"Threshold    : {item['threshold_ms']} ms")
            print("-" * 40)
    else:
        print("No blocking calls exceeded the threshold.")

    print("\nAnalysis completed.")


if __name__ == "__main__":
    run_detector()
