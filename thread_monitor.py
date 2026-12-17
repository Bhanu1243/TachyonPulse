import threading

def get_thread_metrics():

    threads = threading.enumerate()

    thread_details = []

    for thread in threads:
        thread_details.append({
            "Thread Name": thread.name,
            "Thread ID": thread.ident,
            "Is Alive": thread.is_alive(),
            "Is Daemon": thread.daemon
        })

    return {
        "Total Threads": threading.active_count(),
        "Threads": thread_details
    }


if __name__ == "__main__":
    print("===== TachyonPulse Thread Monitor =====")

    metrics = get_thread_metrics()

    print("Total Threads:", metrics["Total Threads"])

    for thread in metrics["Threads"]:
        print(thread)

    print("======================================")