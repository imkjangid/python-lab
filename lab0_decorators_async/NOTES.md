# Experiment 1: Removing `@functools.wraps(func)`
**Broke:** Commented out `@functools.wraps(func)` inside `log_execution_time`.
**Error:** `fetch_user_profile.__name__` becam `"wrapper"` and `__doc__` became `None`.
**Why:** Returning `wrapper` replaces the original function reference along with its metadata.
**Fix:** Always apply `@functools.wraps(func)` on wrapper function.

# Experiment 2: Exhausting Retries
**Broke**: Passed `max_attempts=2` to `@retry_on_failure` on a function that succeeds on the 3rd attempt.
**Result**: `ConnectionError` propagated on attempt 2.
**Why**: On the final attempt `(attempt == max_attempts)`, the exception is re-raised instead of swallowed.
**Fix**: Tune `max_attempts` based on expected transient failures and handle final exceptions cleanly.

# Experiment 3: Consuming a Generator Twice
**Broke**: Called `list(rows_stream)` a second time on the same generator object.
**Result**: Second call returned `[]` without printing `OPEN_CONNECTION` or `CLOSE_CONNECTION`.
**Why**: Generators are single-use iterators; once exhausted, they stay empty.
**Fix**: Call `stream_db_rows()` again whenever a fresh stream is needed.