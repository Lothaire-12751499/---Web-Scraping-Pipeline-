BOT_NAME = "toscrape_books"

SPIDER_MODULES = ["toscrape_books.spiders"]
NEWSPIDER_MODULE = "toscrape_books.spiders"

ROBOTSTXT_OBEY = True

CONCURRENT_REQUESTS = 8
DOWNLOAD_DELAY = 0.5
AUTOTHROTTLE_ENABLED = True

DEFAULT_REQUEST_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "ru,en;q=0.8",
}

ITEM_PIPELINES = {
    "toscrape_books.pipelines.CleanWhitespacePipeline": 300,
}
