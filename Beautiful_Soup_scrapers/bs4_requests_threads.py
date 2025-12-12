import requests
from bs4 import BeautifulSoup
import time
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed

URL = "https://quotes.toscrape.com"
RUNS = 1000
THREADS = 50  
OUTPUT_FILE = "quotes_bs4_threaded_times.csv"

def fetch_and_parse(run_id):
    request_start = time.time()
    response = requests.get(URL)
    request_end = time.time()
    request_time = request_end - request_start

    parse_start = time.time()
    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.select(".quote .text")
    parse_end = time.time()
    parse_time = parse_end - parse_start

    return {
        "run_id": run_id,
        "request_time": request_time,
        "parse_time": parse_time,
        "quotes_count": len(quotes)
    }

start_total = time.time() 

results = []

with ThreadPoolExecutor(max_workers=THREADS) as executor:
    futures = [executor.submit(fetch_and_parse, i) for i in range(1, RUNS + 1)]
    
    for idx, future in enumerate(as_completed(futures), 1):
        result = future.result()
        results.append(result)
        if idx % 50 == 0:
            print(f"Completed {idx}/{RUNS}")

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["run_id", "request_time", "parse_time", "quotes_count"])
    writer.writeheader()
    writer.writerows(results)

end_total = time.time()
total_time = end_total - start_total
print(f"Saved results to {OUTPUT_FILE}")
print(f"Total script runtime: {total_time:.2f} seconds")