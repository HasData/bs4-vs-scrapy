import scrapy
from bs4 import BeautifulSoup


class BadHtmlSpider(scrapy.Spider):
    """Scrapy fetches, BeautifulSoup parses.

    badhtml.com serves deliberately broken markup, and BS4's tolerant
    traversal handles it where raw selectors give up. The trade is memory
    (BS4 builds the whole tree) for parsing flexibility, while the Scrapy
    engine keeps its asynchronous speed.
    """

    name = "quotes_test"
    allowed_domains = ["badhtml.com"]
    start_urls = ["https://badhtml.com/"]

    def parse(self, response):
        soup = BeautifulSoup(response.text, "html.parser")
        data = {}

        article = soup.find("article")
        h1_tag = article.find("h1") if article else None
        data["H1"] = h1_tag.text.strip() if h1_tag else ""

        article_links = []
        if article:
            for a in article.find_all("a"):
                article_links.append({
                    "Link": a.get("href"),
                    "Text": a.get_text(strip=True),
                })
        data["Article Links"] = article_links

        tips = []
        tip_list = soup.find("ul", class_="tiplist")
        if tip_list:
            for li in tip_list.find_all("li"):
                tips.append(li.get_text(strip=True))
        data["Tips"] = tips

        footer_links = []
        footnotes = soup.find(id="footnotes")
        if footnotes:
            for a in footnotes.find_all("a"):
                footer_links.append({
                    "Footer link": a.get("href"),
                    "Text": a.get_text(strip=True),
                })
        data["Footer Links"] = footer_links

        yield data
