# Tokopedia Indonesia Scraper API & SDK (Zero Proxy · 64-Bit Shops · Reviews)

<div align="center">

<a href="https://apify.com/jistudio/tokopedia-scraper">
  <img src="https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/tokopedia-actor-icon-512.png" width="128" height="128" alt="Tokopedia Indonesia Scraper" />
</a>

**Extract Tokopedia Indonesia search results, IDR pricing, parsed `"rb+"` sold counts, full PDP descriptions & SKU variants, classic & 64-bit Official Store catalogs, and privacy-masked buyer reviews at 256 MB RAM — no proxy or login cookies required.**

[![Run on Apify Store](https://img.shields.io/badge/Apify%20Actor-jistudio%2Ftokopedia--scraper-03AC0E?style=for-the-badge)](https://apify.com/jistudio/tokopedia-scraper)
[![CI](https://github.com/jistudiodev/tokopedia-scraper-api/actions/workflows/ci.yml/badge.svg)](https://github.com/jistudiodev/tokopedia-scraper-api/actions/workflows/ci.yml)

</div>

---

## Key Capabilities

- **5 Production Modes**: `search_products`, `product_detail`, `shop_products`, `product_reviews`, and `auto_start_urls` (supports `tokopedia.link` shortlinks).
- **Classic + 64-Bit Migrated Store Support**: Works seamlessly with newer TikTok Shop-migrated 64-bit Official Store IDs (e.g., `skintificid`) and legacy Tokopedia shops.
- **Full Variant SKU & Indonesian Sold Parsing**: Converts `"3rb+ terjual"` -> `3000`, extracts all variant combinations & exact stock, and computes verified `discountPct`.
- **Privacy-Safe Reviews**: Masks unmasked reviewer names (`N***a`) and redacts phone/email strings automatically.
- **Zero-Proxy Cost Advantage**: Runs in **3–6 seconds** on **256 MB RAM** with `$0` start fee and Pay-Per-Event from `$1.50 -> $0.975 / 1,000` items.

---

## Quickstart

### Python (Zero Dependencies)
```python
import os
from python.tokopedia_client import TokopediaScraperClient

client = TokopediaScraperClient(apify_token=os.environ["APIFY_TOKEN"])
items = client.search_products(keywords=["skintific"], official_store_only=True, sort_by="most_sold", max_items=20)
print(items[0]["title"], items[0]["priceFormatted"], items[0]["soldCount"])
```

### Node.js 18+ (Zero Dependencies)
```javascript
import { TokopediaScraperClient } from "./node/index.mjs";

const client = new TokopediaScraperClient(process.env.APIFY_TOKEN);
const reviews = await client.getProductReviews({
  productUrls: ["https://www.tokopedia.com/logitech/logitech-b175-wireless-mouse-black"],
  reviewSort: "helpful",
  maxItems: 20,
});
console.log(reviews.length, reviews[0].rating);
```

### Ready-to-Import n8n Price & Sales Tracker
Import [`workflows/n8n-tokopedia-price-tracker.json`](./workflows/n8n-tokopedia-price-tracker.json) into n8n and set `APIFY_TOKEN` + `ALERT_WEBHOOK_URL`.

---

## Companion Links
- **Live Actor**: https://apify.com/jistudio/tokopedia-scraper
- **All JiStudio Scrapers**: https://github.com/jistudiodev · https://github.com/jistudiodev
- **License**: MIT — Independent SDK; not affiliated with PT Tokopedia.
