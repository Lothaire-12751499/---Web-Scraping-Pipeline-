import scrapy

class BookItem(scrapy.Item):
    title = scrapy.Field()
    price_gbp = scrapy.Field()
    availability = scrapy.Field()
    rating = scrapy.Field()
    category = scrapy.Field()
    product_page_url = scrapy.Field()
