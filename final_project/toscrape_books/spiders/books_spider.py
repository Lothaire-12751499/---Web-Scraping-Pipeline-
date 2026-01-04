import re
import scrapy
from urllib.parse import urljoin

from toscrape_books.items import BookItem

RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response):
        first_category = response.css("div.side_categories ul li ul li a::attr(href)").get()
        if first_category:
            yield response.follow(first_category, callback=self.parse_category)
        else:
            yield from self.parse_category(response)

    def parse_category(self, response):
        category = response.css("ul.breadcrumb li.active::text").get()
        category = category.strip() if category else None

        for card in response.css("article.product_pod"):
            title = card.css("h3 a::attr(title)").get()
            price_text = card.css("p.price_color::text").get()  # '£51.77'
            availability_parts = card.css("p.instock.availability::text").getall()
            availability = " ".join([a.strip() for a in availability_parts if a.strip()])

            rating_class = card.css("p.star-rating::attr(class)").get() or ""
            m = re.search(r"star-rating\s+(\w+)", rating_class)
            rating_word = m.group(1) if m else None
            rating = RATING_MAP.get(rating_word) if rating_word else None

            rel_url = card.css("h3 a::attr(href)").get()
            product_url = urljoin(response.url, rel_url)

            yield BookItem(
                title=title,
                price_gbp=float(price_text.replace("£", "")) if price_text else None,
                availability=availability,
                rating=rating,
                category=category,
                product_page_url=product_url,
            )

        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse_category)
