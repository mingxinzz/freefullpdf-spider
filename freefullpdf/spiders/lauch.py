import scrapy
from freefullpdf.items import FreefullpdfItem
from scrapy_redis.spiders import RedisSpider  #导入RedisSpider


class LauchSpider(RedisSpider):
    redis_key = 'db:start_urls'  # 开启爬虫钥匙
    name = "lauch"

    # allowed_domains = ["www.freefullpdf.com"]
    # start_urls = ["https://www.freefullpdf.com/papers/"]

    def parse(self, response):
        article_img_srcs = response.xpath("//article/div/div/div/div[1]/a/img/@src")
        article_img_alts = response.xpath("//article/div/div/div/div[1]/a/img/@alt")
        article_title = response.xpath("//article/div/div/div/div[2]/h2/a/text()")
        article_src = response.xpath("//*/div/div/div/div[1]/a/@href")

        for i in range(len(article_img_srcs)):
            item = FreefullpdfItem(src=article_img_srcs[i].extract(), alt=article_img_alts[i].extract(),
                                   title=article_title[i].extract())
            yield scrapy.Request(str(article_src[i]), callback=self.get_detail, meta={'info': item})

    def get_detail(self, response):
        items = FreefullpdfItem()

        info = response.meta["info"]
        items.update(info)

        content = response.xpath('//p/text()').extract()[0]
        items['content'] = content

        yield items
