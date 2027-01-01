from lxml import html
import json
from urllib.parse import urljoin
from datetime import datetime

with open('quotes_test.html','r',encoding='utf-8') as f:
    data=f.read()

tree=html.fromstring(data)

main = tree.xpath("//div[@class='quote']")

new_data = []

for i in main:
    quote_data = {
        "name": i.xpath("string(.//span[@class='text'])"),
        "author_name": i.xpath("string(.//small)"),
        "tags": i.xpath(".//div[@class='tags']/a/text()")
    }
    new_data.append(quote_data)


now = datetime.now()
scrap_time = now.strftime('%Y-%m-%dT%H:%M:%S')

add_data = {
    "all_data": new_data,
    "scraped_at": scrap_time,
}

with open("output.json","w",encoding='utf-8') as file:
    json.dump(add_data,file,indent=4)
