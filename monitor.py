import psutil

def get_system_metrics():
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()

    return {
        "CPU Usage": f"{cpu_usage}%",
        "Total Memory": f"{memory.total / (1024**3):.2f} GB",
        "Used Memory": f"{memory.used / (1024**3):.2f} GB",
        "Available Memory": f"{memory.available / (1024**3):.2f} GB",
        "Memory Usage": f"{memory.percent}%"
    }


if __name__ == "__main__":
    print("===== TachyonPulse Monitor =====")

    results = get_system_metrics()

    for key, value in results.items():
        print(f"{key}: {value}")

    print("================================")