class CleanWhitespacePipeline:
    def process_item(self, item, spider):
        for k, v in item.items():
            if isinstance(v, str):
                item[k] = " ".join(v.split())
        return item
