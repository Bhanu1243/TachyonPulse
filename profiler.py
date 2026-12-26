
import time
from functools import wraps


def profile_function(func=None, *, report=True):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            start = time.perf_counter()
            result = function(*args, **kwargs)
            elapsed_ms = (time.perf_counter() - start) * 1000

            if report:
                print(
                    f"{function.__name__}: "
                    f"{elapsed_ms:.2f} ms"
                )

            return result

        return wrapper

    if func is None:
        return decorator

    return decorator(func)
