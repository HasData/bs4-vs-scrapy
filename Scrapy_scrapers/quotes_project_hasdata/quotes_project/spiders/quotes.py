import scrapy
import time
import csv

class QuotesSpider(scrapy.Spider):
    name = "quotes_test"
    allowed_domains = ["quotes.toscrape.com", "api.hasdata.com"]
    TARGET = "https://quotes.toscrape.com"

    custom_settings = {
        # CSV output
        "FEEDS": {
            "quotes_times.csv": {"format": "csv", "overwrite": True},
        }
    }

    async def start(self):
        # Scrapy 2.13+ calls start(); older versions call start_requests().
        for request in self.start_requests():
            yield request

    def start_requests(self):
        for i in range(5):  # 5 runs, each one costs API credits
            yield scrapy.Request(
                url=self.TARGET,
                callback=self.parse,
                dont_filter=True,  # the runs hit one URL on purpose, keep the dupefilter out
                meta={'run_id': i+1, 'request_start': time.time()}
            )

    def parse(self, response):
        request_start = response.meta.get('request_start')
        if request_start is None:
            return  # a request that did not come from start_requests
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
