import scrapy
import time
import csv

class QuotesSpider(scrapy.Spider):
    name = "quotes_test"
    allowed_domains = ["quotes.toscrape.com", "api.hasdata.com"]
    start_urls = ["https://quotes.toscrape.com"]

    custom_settings = {
        # CSV output
        "FEEDS": {
            "quotes_times.csv": {"format": "csv", "overwrite": True},
        }
    }

    def start_requests(self):
        for i in range(5):  # 1000 runs
            yield scrapy.Request(
                url=self.start_urls[0],
                callback=self.parse,
                meta={'run_id': i+1, 'request_start': time.time()}
            )

    def parse(self, response):
        request_start = response.meta['request_start']
        request_end = time.time()
        request_time = request_end - request_start

        parse_start = time.time()
        quotes = [q.css('.text::text').get() for q in response.css('.quote')]
        parse_end = time.time()
        parse_time = parse_end - parse_start

        yield {
            'run_id': response.meta['run_id'],
            'request_time': request_time,
            'parse_time': parse_time,
            'quotes_count': len(quotes)
        }
