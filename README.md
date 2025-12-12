![Python](https://img.shields.io/badge/python-3.13+-blue)
![Scrapy](https://img.shields.io/badge/Scrapy-Framework-green)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-Parser-yellow)

# Web Scraping Experiments: BeautifulSoup vs Scrapy

[![HasData_bannner](banner.png)](https://hasdata.com/)

This repository contains multiple web scraping examples using different Python tools and techniques. It serves as a comparison of **BeautifulSoup** and **Scrapy**, along with some advanced variations like threading, asyncio, and middleware usage.

## Table of Contents

1. [Project Structure](#project-structure)
2. [Included Scrapers](#included-scrapers)
   - [BeautifulSoup + Requests](#1-beautifulsoup--requests)
   - [Scrapy](#2-scrapy)
3. [How to Run](#how-to-run)
   - [BeautifulSoup scripts](#beautifulsoup-scripts)
   - [Scrapy projects](#scrapy-projects)
4. [Notes](#notes)


## Project Structure

```

Beautiful_Soup_scrapers/
├── bs4_asyncio_aiohttp.py        # Scraper using asyncio + aiohttp + BeautifulSoup
├── bs4_requests_threads.py       # Scraper using threading + requests + BeautifulSoup
└── only_bs4_and_requests.py      # Simple scraper using requests + BeautifulSoup

Scrapy_scrapers/
├── badhtml_messy_project/        # Scrapy project for scraping quotes
├── quotes_project/               # Standard Scrapy project scraping quotes
└── quotes_project_hasdata/       # Scrapy project using HasData API middleware

banner.png                        # banner image
README.md

```

## Included Scrapers

### 1. BeautifulSoup + Requests
- `only_bs4_and_requests.py`  
  Basic web scraping using requests and BeautifulSoup.
  
- `bs4_requests_threads.py`  
  Uses Python threading to speed up multiple requests concurrently.
  
- `bs4_asyncio_aiohttp.py`  
  Uses `asyncio` and `aiohttp` for asynchronous scraping.

### 2. Scrapy
- `quotes_project/`  
  Standard Scrapy project for scraping quotes from [quotes.toscrape.com](http://quotes.toscrape.com/).

- `quotes_project_hasdata/`  
  Scrapy project enhanced with **HasData API** as middleware.

- `badhtml_messy_project/quotes_project/`  
  Scrapy project combining Scrapy and BeautifulSoup for scraping [badhtml.com](https://badhtml.com/).


## How to Run

### BeautifulSoup scripts

```bash
python Beautiful_Soup_scrapers/only_bs4_and_requests.py
python Beautiful_Soup_scrapers/bs4_requests_threads.py
python Beautiful_Soup_scrapers/bs4_asyncio_aiohttp.py
```

### Scrapy projects

Navigate to the project folder:

```bash
cd Scrapy_scrapers/quotes_project
scrapy crawl quotes -o quotes.json
```

For `quotes_project_hasdata`:

```bash
cd Scrapy_scrapers/quotes_project_hasdata
scrapy crawl quotes -o quotes_hasdata.json
```

For `badhtml_messy_project` (Scrapy + BeautifulSoup):

```bash
cd Scrapy_scrapers/badhtml_messy_project/quotes_project
scrapy crawl badhtml -o badhtml.json
```

## Notes

* Each scraper saves results in structured JSON format.
* BeautifulSoup scripts are simpler and better for small projects.
* Scrapy projects are scalable, support pipelines, middlewares, and asynchronous scraping.
* Advanced scripts (threading, asyncio) demonstrate performance improvements for multiple requests.


## 📎 More Resources

* The article with results: [Scrapy vs. Beautiful Soup: The 2025 Engineering Benchmark](https://hasdata.com/blog/scrapy-vs-beautifulsoup)
* Discord: [Join the community](https://discord.com/invite/QeuPtWpkAt)
* Star this repo if helpful ⭐