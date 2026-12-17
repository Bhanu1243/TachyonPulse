import os
import psutil

def get_process_metrics():

    process = psutil.Process(os.getpid())

    return {
        "Process ID": process.pid,
        "Process Name": process.name(),
        "CPU Usage": f"{process.cpu_percent(interval=1)}%",
        "Memory Usage": f"{process.memory_info().rss / (1024**2):.2f} MB",
        "Thread Count": process.num_threads(),
        "Status": process.status()
    }


if __name__ == "__main__":
    print("===== TachyonPulse Process Monitor =====")

    metrics = get_process_metrics()

    for key, value in metrics.items():
        print(f"{key}: {value}")

    print("========================================")