import asyncio
import aiohttp
from bs4 import BeautifulSoup
import time
import csv

URL = "https://quotes.toscrape.com"
RUNS = 1000
OUTPUT_FILE = "quotes_bs4_async_times.csv"
CONCURRENT_REQUESTS = 50  

results = []

async def fetch(session, url, run_id):
    request_start = time.time()
    async with session.get(url) as response:
        text = await response.text()
    request_end = time.time()
    request_time = request_end - request_start

    parse_start = time.time()
    soup = BeautifulSoup(text, "html.parser")
    quotes = soup.select(".quote .text")
    parse_end = time.time()
    parse_time = parse_end - parse_start

    return {
        "run_id": run_id,
        "request_time": request_time,
        "parse_time": parse_time,
        "quotes_count": len(quotes)
    }

async def main():
    start_total = time.time()
    connector = aiohttp.TCPConnector(limit=CONCURRENT_REQUESTS)
    async with aiohttp.ClientSession(connector=connector) as session:
        tasks = []
        for run_id in range(1, RUNS + 1):
            tasks.append(fetch(session, URL, run_id))

        for i in range(0, len(tasks), CONCURRENT_REQUESTS):
            batch = tasks[i:i + CONCURRENT_REQUESTS]
            batch_results = await asyncio.gather(*batch)
            results.extend(batch_results)

    end_total = time.time()
    total_time = end_total - start_total

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["run_id", "request_time", "parse_time", "quotes_count"])
        writer.writeheader()
        writer.writerows(results)

    print(f"Total script runtime: {total_time:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())
