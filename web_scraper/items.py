# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class WebScraperItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    pass


class QuoteItem(scrapy.Item):
    """
    Item para almacenar datos de citas extraídas
    """
    text = scrapy.Field()
    author = scrapy.Field()
    tags = scrapy.Field()
