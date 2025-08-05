import json

import scrapy
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule

class NikeSpider(CrawlSpider):
    name = "Nike"
    allowed_domains = ["www.nike.com.cn"]
    start_urls = ["https://www.nike.com.cn/w"]
    custom_settings = {
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'DOWNLOAD_DELAY': 2,
        'ROBOTSTXT_OBEY': False,
        'FEEDS':{
            'nike_profucts.json':{
            'format': 'json',
            'encoding':'utf-8',
            'indent': 4
            }
        }
    }
    max_details = 40
    detail_count = 0
    rules = (
        Rule(LinkExtractor(allow=r"https://www.nike.com.cn/t.*"), callback="parse_context", follow=True),
    )

    def parse_context(self, response):

        if self.detail_count>=self.max_details:
            return
        self.detail_count+=1
        print(f"处理第{self.detail_count}个详情页")

        title = response.xpath('//*[@id="pdp_product_title"]/text()').get()
        price = response.xpath('//*[@id="price-container"]/span/text()').get()
        color = response.xpath('//*[@id="product-description-container"]/ul/li[1]/text()').getall()
        color_li =color[-1]
        size_items = response.xpath('//*[@id="size-selector"]/fieldset/div[1]/div/div[8]/label/text').getall()

        sku = response.xpath('//*[@id="product-description-container"]/ul/li[2]/text()[3]').get()
        detail = response.xpath('//*[@id="product-description-container"]/p/text()').get(default="").strip()
        img_url = response.xpath('//*[@id="mobile-image-carousel"]/ul/li[1]/div/img/@src').get(default="").strip()
        item ={"标题": title,
               "价格": price,
               "颜色": color_li,
               "尺寸": size_items,
               "货号": sku,
               "详情": detail,
               "图片": img_url
               }
        self.logger.info(f"'商品信息':{item}")
        return item
