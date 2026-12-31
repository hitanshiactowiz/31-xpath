from lxml import html
import json
from urllib.parse import urljoin
from datetime import datetime

with open('index.html','r',encoding='utf-8') as f:
    data=f.read()

tree=html.fromstring(data)
# print(tree)

book_name = tree.xpath("string(//div/h1/text())")

price = tree.xpath("string(//article//p[@class='price_color']/text())")
clean_price = float(price.replace('£','').strip())

# product_description
description = tree.xpath("string(//article[@class='product_page']/p/text())")

base_url = "https://books.toscrape.com/"

image_url = tree.xpath("string(//div[@class='item active']/img/@src)")

# product Information
main_table_path = tree.xpath("//table[@class='table table-striped']/tr")
product_info = {}
for items in main_table_path:
    key = items.xpath("string(.//th)")
    value = items.xpath("string(.//td)")

    if value.startswith('£'):
        value = float(value.replace('£','').strip())

    product_info[key] = value

now = datetime.now()
scrap_time = now.strftime('%Y-%m-%dT%H:%M:%S')

add_data = {
    "name": book_name,
    "currency": '£',
    "price": clean_price,
    "product_description": description,
    "image": urljoin(base_url,image_url),
    "product_information": product_info,
    "scraped_at": scrap_time,
}

with open("output.json","w",encoding='utf-8') as file:
    json.dump(add_data,file,ensure_ascii=False,indent=4)
    