"""
Offers easier Thread management
concurrent.futures.ThreadPoolExecutor manages a pool of threads automatically

with ThreadPoolExecutor(max_workers = <thread size>) as executor:
    future = executor.submit(function_name, argument)
    result = future.result()



If working on collection ->
with ThreadPoolExecutor(max_worker = <thread_size>) as excutor:
    futures = {executor.submit(function, arguments): }

"""

from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def download_file(filename):
    print(f"⬇ Starting: {filename}")
    time.sleep(2)                   # simulate download
    print(f"✅ Done: {filename}")
    return f"{filename} completed"


files = ["report.pdf", "data.csv", "image.png",
         "video.mp4", "archive.zip"]

start = time.time()

# with ThreadPoolExecutor(max_workers=4) as executor:
#     futures = {executor.submit(download_file, file): file for file in files}

#     for future in as_completed(futures):
#         result = future.result()
#         print(f"Result: {result}")


with ThreadPoolExecutor(max_workers=4) as executor:
    results = executor.map(download_file, files)

    for result in results:
        print(result)


print(f"\nAll done in {time.time() - start:.2f}s")

# max_workers = number of threads in pool


