import threading
import time

def worker():
    thread_name = threading.current_thread().name

    start = time.perf_counter()

    time.sleep(2)

    end = time.perf_counter()

    print(f"Thread: {thread_name}")
    print(f"Execution Time: {end - start:.4f} seconds")


threads = []

for i in range(3):
    t = threading.Thread(
        target=worker,
        name=f"Worker-{i+1}"
    )

    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("TachyonPulse Thread Profiler Working!")
