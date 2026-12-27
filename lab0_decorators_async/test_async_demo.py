import asyncio
import time

from async_demo_typed import blocking_disk_read, fetch_api_data, main

def test_fetch_api_data() -> None:
    result = asyncio.run(fetch_api_data("users_api", 0.05))
    assert result == "users_api-data"

def test_blocking_disk_read() -> None:
    result = blocking_disk_read("report.csv", 0.05)
    assert result == "report.csv-content"
    
def test_main_runs_tasks_concurrently() -> None:
    start = time.perf_counter()
    results = asyncio.run(main())
    elapsed = time.perf_counter() - start
    
    assert results == [
        "users_api-data",
        "orders_api-data",
        "report.csv-content",
    ]
    
    # 3. tasks of 1.0s each should finished concurrently in well under 2.0s
    assert elapsed < 2.0