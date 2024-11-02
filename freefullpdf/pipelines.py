import json


class FreefullpdfPipeline:
    i = 0

    def open_spider(self, spider):
        self.fp = open("./resource/article" + self.i + ".json", 'a', encoding='utf-8')
        self.i += 1

    def process_item(self, item, spider):
        # 将item写入json文件
        line = json.dumps(dict(item), ensure_ascii=False) + "\n"
        self.fp.write(line)
        return item

    def close_spider(self, spider):
        self.fp.close()
