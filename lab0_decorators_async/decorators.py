import functools
import time

# ==========================================
# PART 1: DECORATORS
# ==========================================

def log_execution_time(func):
    # Preserve original function name and docstring
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        print(f"{func.__name__} completed in {elapsed_ms:.2f} ms.")
        return result
    
    return wrapper

def retry_on_failure(max_attemps=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attemps+1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    if attempt == max_attemps:
                        raise exc
                    print(f"Attemp {attempt} failed for {func.__name__}. Retrying...")
        return wrapper
    
    return decorator

# ==========================================
# PART 2: GENERATOR (Setup & Cleanup)
# ==========================================

def stream_db_rows():
    print("OPEN_CONNECTION")
    try:
        yield {"id": 1, "status": "active"}
        yield {"id": 2, "status": "pending"}
    finally:
        print("CLOSE_CONNECTION")

# Break-It Targets

@log_execution_time
def fetch_user_profile(user_id):
    """Fetch a mock user profile by ID"""
    time.sleep(0.05)
    return {"id": str(user_id), "name": "Kapil"}

attempt_counter = 0

@retry_on_failure(max_attemps=3)
def call_payment_gateway(amount):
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
    print("First conumption:", list(rows_stream))
    rows_stream = stream_db_rows()
    print("Second conumption:", list(rows_stream))