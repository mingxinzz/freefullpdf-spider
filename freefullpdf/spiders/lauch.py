import scrapy
from freefullpdf.items import FreefullpdfItem

class LauchSpider(scrapy.Spider):
    name = "lauch"
    allowed_domains = ["www.freefullpdf.com"]
    start_urls = ["https://www.freefullpdf.com/papers/"]

    def parse(self, response):
        article_img_srcs = response.xpath("//article/div/div/div/div[1]/a/img/@src")
        article_img_alts = response.xpath("//article/div/div/div/div[1]/a/img/@alt")
        article_title = response.xpath("//article/div/div/div/div[2]/h2/a/text()")

        for i in range(len(article_img_srcs)):
            article = FreefullpdfItem(src=article_img_srcs[i].extract(), alt=article_img_alts[i].extract(), title=article_title[i].extract(),content="1")
            yield article

