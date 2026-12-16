
import time
import cProfile
import pstats


def cpu_task():
    total = 0

    for i in range(5_000_000):
        total += i * i

    return total


def run_profiler():
    profiler = cProfile.Profile()

    print("========== TachyonPulse CPU Profiler ==========")

    profiler.enable()

    start = time.perf_counter()
    result = cpu_task()
    end = time.perf_counter()

    profiler.disable()

    print("CPU Task Result:", result)
    print("Execution Time:", round(end - start, 4), "seconds")

    stats = pstats.Stats(profiler)
    stats.sort_stats("cumulative")
    stats.print_stats(10)

    stats.dump_stats("cpu_profile.prof")

    print("CPU profiling completed!")
    print("Report saved: cpu_profile.prof")


if __name__ == "__main__":
    run_profiler()
