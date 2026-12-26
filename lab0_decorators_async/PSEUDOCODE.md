# 1. Basic Decorator Pattern (@timer)

FUNCTION log_execution_time(func):
    # Apply @functools.wraps(func) to preserve original function metadata
    FUNCTION wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        PRINT f"{func.__name__} completed in {elapsed_ms:.2f} ms"
        RETURN result
    RETURN wrapper

# 2. Parameterized Decorator Pattern (@retry(times=3))

FUNCTION retry_on_failure(max_attempts):        # 1. Factory: captures retry config
    FUNCTION decorator(func):                   # 2. Decorator: captures target function
        @functools.wraps(func)
        FUNCTION wrapper(*args, **kwargs):      # 3. Wrapper: executes on every call
            FOR attempt FROM 1 TO max_attempts:
                TRY:
                    RETURN func(*args, **kwargs)
                EXCEPT Exception AS exc:
                    IF attempt == max_attempts:
                        RAISE exc               # Final attempt failed: propagate error
                    PRINT f"Attempt {attempt} failed for {func.__name__}. Retrying..."
        RETURN wrapper
    RETURN decorator

# 3. Generator Setup & Cleanup Pattern

FUNCTION stream_db_rows():
    PRINT "OPEN_CONNECTION"
    TRY:
        YIELD {"id": 1, "status": "active"}
        YIELD {"id": 2, "status": "pending"}
    FINALLY:
        PRINT "CLOSE_CONNECTION"