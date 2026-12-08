import os
from python.tokopedia_client import TokopediaScraperClient

client = TokopediaScraperClient(apify_token=os.environ["APIFY_TOKEN"])
items = client.search_products(keywords=["skintific"], official_store_only=True, sort_by="most_sold", max_items=10)
for p in items[:5]:
    print(f"{p.get('title')} | Rp{p.get('priceIdr')} | Sold: {p.get('soldCount')} ({p.get('soldText')}) | {p.get('shopName')}")
