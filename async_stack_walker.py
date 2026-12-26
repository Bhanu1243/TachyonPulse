
import asyncio
import json


def collect_async_stacks():

    tasks = asyncio.all_tasks()
    results = []

    for task in tasks:

        stack_info = {
            "task_name": task.get_name(),
            "status": "completed" if task.done() else "running",
            "stack": []
        }

        for frame in task.get_stack():

            stack_info["stack"].append({
                "function": frame.f_code.co_name,
                "file": frame.f_code.co_filename,
                "line": frame.f_lineno
            })

        results.append(stack_info)

    return results


async def sample_task(name, delay):

    print(f"{name} started")

    await asyncio.sleep(delay)

    print(f"{name} completed")


async def main():

    task1 = asyncio.create_task(
        sample_task("Task One", 3),
        name="TachyonPulse-Task-One"
    )

    task2 = asyncio.create_task(
        sample_task("Task Two", 4),
        name="TachyonPulse-Task-Two"
    )

    await asyncio.sleep(1)

    print("\nTachyonPulse Async Stack Walker")
    print("=" * 40)

    stacks = collect_async_stacks()

    for item in stacks:

        print("\nTask:", item["task_name"])
        print("Status:", item["status"])

        for frame in item["stack"]:

            print("Function:", frame["function"])
            print("File:", frame["file"])
            print("Line:", frame["line"])

    with open(
        "async_stack_report.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(stacks, file, indent=4)

    print("\nAsync stack report saved successfully!")

    await asyncio.gather(task1, task2)


if __name__ == "__main__":
    asyncio.run(main())
