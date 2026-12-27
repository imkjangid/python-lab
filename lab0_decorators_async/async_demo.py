import asyncio
import time

# ==========================================
# PART 1: ASYNC I/O (Non-blocking)
# ==========================================

async def fetch_api_data(name, delay):
    # Simulate an async HTTP call using non-blocking asyncio.sleep
    print(f"[{name}] Request started")
    await asyncio.sleep(delay)
    print(f"[{name}] Request finishied")
    return f"{name}-data"

# ==========================================
# PART 2: BLOCKING SYNC CODE IN A THREAD
# ==========================================

def blocking_disk_read(file_name, delay):
    # Simulate a blocking sync function (e.g., legacy library or heavy I/O)
    print(f"[{file_name}] Disk read started (blocking)")
    time.sleep(delay)
    print(f"[{file_name}] Disk read finished.")
    return f"{file_name}-content"

async def main():
    start = time.perf_counter()
    
    # Run all 3 tasks concurrently instead of one-by-one.
    # asyncio.to_thread offloads the blocking function to a background thread.
    
    # it directly block the main thread for 1s
    # disk_result = blocking_disk_read("report.csv", 1.0)           # [ BREAK-IT: uncomment this. ]
    
    results = await asyncio.gather(
        fetch_api_data("users_api", 1.0),
        fetch_api_data("orders_api", 1.0),
        asyncio.to_thread(blocking_disk_read, "report.csv", 1.0),   # [ BREAK-IT : comment this ]
    )
    
    elapsed = time.perf_counter() - start
    print("\nResult:", results)
    # print("\nResult:", [*results, disk_result])                   # [ BREAK-IT: uncomment this. ]
    # print(f"Total time: {elapsed:.2f}s (blocked -> ~2.0s)")       # [ BREAK-IT: uncomment this. ]
    print(f"Total time: {elapsed:.2f}s (expected ~1.0s, not ~3.0s)")# [ BREAK-IT : comment this ]
    
if __name__ == "__main__":
    asyncio.run(main())