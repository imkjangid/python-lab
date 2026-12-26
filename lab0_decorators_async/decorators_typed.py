from collections.abc import Callable, Iterator
import functools
import time
from typing import Any, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

# ============================================
# PART 1: DECORATORS (mypy --strict)
# ============================================

def log_execution_time(func: Callable[P, R]) -> Callable[P, R]:
    # Preserve original function metadata and exact signature
    # @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        print(f"{func.__name__} completed in {elapsed_ms:.2f} ms.")
        return result
    
    return wrapper

def retry_on_failure(max_attempts: int = 3) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    if attempt == max_attempts:
                        raise exc
                    print(f"Attempt {attempt} failed for {func.__name__}. Retrying..")
                    
            # Satisfies mypy --strict for unreachable fallback after the loop
            raise RuntimeError(f"{func.__name__} failed without raising an exception.")
        
        return wrapper
    
    return decorator

# ============================================
# PART 2: GENERATOR (Setup & Cleanup)
# ============================================

def stream_db_rows() -> Iterator[dict[str, Any]]:
    # Generator: simulates lazy streaming of DB rows with guaranteed cleanup.
    print("OPEN_CONNECTION")
    try:
        yield {'id': 1, 'status': "active"}
        yield {'id': 2, 'status': "pending"}
    finally:
        print("CLOSE_CONNECTION")
        
# Break-It Targets

@log_execution_time
def fetch_user_profile(user_id: int) -> dict[str, str]:
    """Fetch a mock user profile by ID."""
    time.sleep(0.05)
    return {"id": str(user_id), "name": "Kapil"}

attempt_counter = 0

@retry_on_failure(max_attempts=3)
def call_payment_gateway(amount: float) -> str:
    """Simulate a flaky payment gateway that succeeds on the 3rd attempt."""
    global attempt_counter
    attempt_counter += 1
    if attempt_counter < 3:
        raise ConnectionError(f"Gateway timeout on attempt {attempt_counter}.")
    return f"Payment of {amount:.2f} processed."

if __name__ == "__main__":
    print("--- 1. Execution Time & Metadata ---")
    profile = fetch_user_profile(101)
    print("Result:", profile)
    print("Function name:", fetch_user_profile.__name__)
    print("Docstring:", fetch_user_profile.__doc__)
    
    print("\n--- 2. Retry on Failure ---")
    print("Status:", call_payment_gateway(210.00))
    
    print("\n--- 3. Generator Setup & Cleanup ---")
    rows_stream = stream_db_rows()
    print("First consumption:", list(rows_stream))
    print("Second consumption:", list(rows_stream))