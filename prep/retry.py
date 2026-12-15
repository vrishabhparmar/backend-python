"""
Program which tries retries a function 3 times on failure 
"""

import functools
import time

def retry(times=3, delay=1):
    """Retry a function up to 'times' attempts on any exception"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None

            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_exception = exc
                    print(f"Attempt {attempt}/{times} failed: {exc}")
                    if attempt < times:
                        # Normal delay
                        time.sleep(delay)

            raise last_exception
        return wrapper
    return decorator


@retry(times=3, delay=1)
def unstable_task():
    print("Trying...")
    raise ValueError("Temporary Failure")

if __name__ == "__main__":
    unstable_task()


