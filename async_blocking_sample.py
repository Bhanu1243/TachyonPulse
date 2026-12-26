
import asyncio
import time


async def blocking_task():
    print("Starting blocking task...")
    time.sleep(0.2)
    print("Blocking task completed.")


async def normal_task():
    await asyncio.sleep(0.1)
    print("Normal async task completed.")


async def main():
    await blocking_task()
    await normal_task()


asyncio.run(main())
