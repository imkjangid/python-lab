# Experiment 1: Removing `@functools.wraps(func)`

- **Broke:** Commented out `@functools.wraps(func)` inside `log_execution_time`.
- **Error:** `fetch_user_profile.__name__` becam `"wrapper"` and `__doc__` became `None`.
- **Why:** Returning `wrapper` replaces the original function reference along with its metadata.
- **Fix:** Always apply `@functools.wraps(func)` on wrapper function.

# Experiment 2: Exhausting Retries
- **Broke**: Passed `max_attempts=2` to `@retry_on_failure` on a function that succeeds on the 3rd attempt.
- **Result**: `ConnectionError` propagated on attempt 2.
- **Why**: On the final attempt `(attempt == max_attempts)`, the exception is re-raised instead of swallowed.
- **Fix**: Tune `max_attempts` based on expected transient failures and handle final exceptions cleanly.

# Experiment 3: Consuming a Generator Twice
- **Broke**: Called `list(rows_stream)` a second time on the same generator object.
- **Result**: Second call returned `[]` without printing `OPEN_CONNECTION` or `CLOSE_CONNECTION`.
- **Why**: Generators are single-use iterators; once exhausted, they stay empty.
- **Fix**: Call `stream_db_rows()` again whenever a fresh stream is needed.

# Experiment 4: Removing `asyncio.to_thread()` inside `asyncio.gather()`
- **Broke:** Replaced `asyncio.to_thread(blocking_disk_read, "report.csv", 1.0)` with a direct `blocking_disk_read("report.csv", 1.0)` call inside asyncio.gather(...).
- **Error:** TypeError: An `asyncio.Future`, a coroutine or an awaitable is required
- **Why:** Python evaluated the synchronous function immediately (blocking for 1.0s) and passed its plain str return value to `gather()`, which only accepts awaitables.
- **Fix:** Always offload blocking sync functions to a background thread using `asyncio.to_thread(...)` when running them inside `asyncio.gather()`. (To see blocking timing without a TypeError, call the sync function above `gather()`, which pushes total time from `~1.0s` to `~2.0s`.)

# Experiment 5: `mypy --strict` Return Type Mismatch on `asyncio.gather()`
- **Broke:** Annotated `async def main() -> list[str]:` and returned `results` directly.
- **Error:** Incompatible return value type (got `"tuple[str, str, str]"`, expected `"list[str]"`) `[return-value]`
- **Why:** With a fixed number of awaitables, `mypy`'s type stubs infer a `tuple[...]` return type for `asyncio.gather()`, even though it returns a `list` at runtime.
- **Fix:** Return `list(results)` to keep both static typing (`mypy --strict`) and runtime behavior aligned.