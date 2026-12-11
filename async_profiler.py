import asyncio
import time
from functools import wraps

def profile_async(func):

    @wraps(func)
    async def wrapper(*args, **kwargs):

        start = time.perf_counter()

        result = await func(*args, **kwargs)

        end = time.perf_counter()

        print(
            f"Async Function: {func.__name__}"
        )
        print(
            f"Execution Time: {end - start:.6f} seconds"
        )

        return result

    return wrapper


@profile_async
async def test_async():
    await asyncio.sleep(2)
    return "Async Profiler Working!"


async def main():
    result = await test_async()
    print(result)
if __name__ == "__main__":
    asyncio.run(main())