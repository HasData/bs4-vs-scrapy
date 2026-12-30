# BeautifulSoup vs Scrapy Experiments

![Python 3.13 or newer badge](https://img.shields.io/badge/python-3.13+-blue) ![Scrapy framework badge](https://img.shields.io/badge/Scrapy-Framework-green) ![BeautifulSoup 4 parser badge](https://img.shields.io/badge/BeautifulSoup4-Parser-yellow)

[![HasData, the web scraping API used in the middleware project](banner.png)](https://hasdata.com/?utm_source=github&utm_medium=syndication&utm_campaign=scrapy-vs-beautifulsoup&utm_content=bs4-vs-scrapy-readme)

This repository contains multiple web scraping examples using different Python tools and techniques. It serves as a comparison of **BeautifulSoup** and **Scrapy**, along with some advanced variations like threading, asyncio, and middleware usage.

In `quotes_project_hasdata`, a downloader middleware sends the requests to the [HasData Web Scraping API](https://hasdata.com/apis/web-scraping-api?utm_source=github&utm_medium=syndication&utm_campaign=scrapy-vs-beautifulsoup&utm_content=bs4-vs-scrapy-readme-link) and hands the response to Scrapy.

[Get an API key](https://app.hasdata.com/sign-up?utm_source=github&utm_medium=syndication&utm_campaign=scrapy-vs-beautifulsoup&utm_content=bs4-vs-scrapy-readme-link) · [API documentation](https://docs.hasdata.com/apis/web-scraping-api/quickstart?utm_source=github&utm_medium=syndication&utm_campaign=scrapy-vs-beautifulsoup&utm_content=bs4-vs-scrapy-readme-link)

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

Two folders, one per stack, plus the parser benchmark.

```

Beautiful_Soup_scrapers/
├── bs4_asyncio_aiohttp.py        # Scraper using asyncio + aiohttp + BeautifulSoup
├── bs4_requests_threads.py       # Scraper using threading + requests + BeautifulSoup
└── only_bs4_and_requests.py      # Simple scraper using requests + BeautifulSoup

Scrapy_scrapers/
├── badhtml_messy_project/        # Scrapy + BeautifulSoup on broken HTML (badhtml.com)
├── quotes_project/               # Standard Scrapy project scraping quotes
└── quotes_project_hasdata/       # Scrapy project using HasData API middleware

benchmark/
├── parser_bench.py               # html.parser vs lxml vs html5lib
└── results/parser_bench.json     # medians and repair output

banner.png                        # banner image
README.md

```

The Scrapy projects keep the standard layout, settings and spiders per folder.

## Included Scrapers

Each entry names its file and what it adds.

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
  Scrapy project combining Scrapy and BeautifulSoup for messy, broken markup.


## How to Run

No shared setup, each script is self-contained. One command installs the libraries they import, `lxml` and `html5lib` included for the parser benchmark:

```bash
pip install requests beautifulsoup4 aiohttp scrapy lxml html5lib
```

### BeautifulSoup scripts

Run them straight from the repo root.

```bash
python Beautiful_Soup_scrapers/only_bs4_and_requests.py
python Beautiful_Soup_scrapers/bs4_requests_threads.py
python Beautiful_Soup_scrapers/bs4_asyncio_aiohttp.py
```

The three scripts fetch the same pages, so timings compare directly.

### Scrapy projects

Navigate to the project folder:

```bash
cd Scrapy_scrapers/quotes_project
scrapy crawl quotes_test -o quotes.json
```

For `quotes_project_hasdata`, put your HasData API key into `HASDATA_API_KEY` in `quotes_project/settings.py` first:

```bash
cd Scrapy_scrapers/quotes_project_hasdata
scrapy crawl quotes_test -o quotes_hasdata.json
```

For `badhtml_messy_project` (Scrapy + BeautifulSoup):

```bash
cd Scrapy_scrapers/badhtml_messy_project/quotes_project
scrapy crawl quotes_test -o badhtml.json
```

Each crawl writes its JSON (`-o`) into the folder you run it from. `quotes_project` and `quotes_project_hasdata` also write the same timing rows to `quotes_times.csv`.

## Notes

* BeautifulSoup scripts write their timings to CSV (`quotes_bs4_*_times.csv`); Scrapy crawls write JSON with `-o`.
* BeautifulSoup scripts are simpler and better for small projects.
* Scrapy projects are scalable, support pipelines, middlewares, and asynchronous scraping.
* Advanced scripts (threading, asyncio) demonstrate performance improvements for multiple requests.


## Parser Benchmark

`benchmark/` measures the three parsers Beautiful Soup can run: `html.parser`, `lxml` and `html5lib`. Two real documents (a 50 KB catalogue page and a 798 KB Wikipedia article), 30 repetitions each, medians in `benchmark/results/parser_bench.json`. On the large document `lxml` parses in 353 ms against 485 ms for `html.parser` and 1,007 ms for `html5lib`. The results file also records how each parser repairs an unclosed `<p>` chain and misnested inline tags, the two cases where they genuinely disagree.

## 📎 More Resources

* The article with results: [Scrapy vs Beautiful Soup With Speed, Memory and Broken HTML Tests](https://hasdata.com/blog/scrapy-vs-beautifulsoup?utm_source=github&utm_medium=syndication&utm_campaign=scrapy-vs-beautifulsoup&utm_content=bs4-vs-scrapy-readme)
* Discord: [Join the community](https://hasdata.com/join-discord)
* Star this repo if helpful ⭐