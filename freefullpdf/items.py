import scrapy


class FreefullpdfItem(scrapy.Item):
    src = scrapy.Field()
    alt = scrapy.Field()
    title = scrapy.Field()
    content = scrapy.Field()


