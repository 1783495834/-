import scrapy


class ZhaobiaoSpiderSpider(scrapy.Spider):
    name = "zhaobiao_spider"
    allowed_domains = ["www.hnsdzjy.com"]
    url='http://www.hnsdzjy.com'
    start_urls = ["http://www.hnsdzjy.com/jydt/002002/002002001/002002001002/moreinfo.html"]
    

    def parse(self, response):
        for item in response.css("li.wb-data-list"):
            title = item.css("a::text").get()
            link = item.css("a::attr(href)").get()
            date = item.css("span.date::text").get()

            yield {
                "title": title,
                "link": self.url+link,
                "date": date,
            }
    def detail_parse(self,response):
        content=response.css("div.wb-article-content").get()
        yield {
            "content":content
        }