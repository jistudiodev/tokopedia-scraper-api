"""Zero-dependency Python client for JiStudio Tokopedia Indonesia Scraper on Apify."""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any


ACTOR_ID = "jistudio~tokopedia-scraper"
APIFY_API_BASE = "https://api.apify.com/v2"


class TokopediaScraperClient:
    """Thin, zero-dependency wrapper for jistudio/tokopedia-scraper on Apify Cloud."""

    def __init__(self, apify_token: str | None = None, timeout: int = 120) -> None:
        self.apify_token = apify_token or os.environ.get("APIFY_TOKEN") or ""
        if not self.apify_token:
            raise ValueError("Missing APIFY_TOKEN. Pass apify_token=... or set APIFY_TOKEN env var.")
        self.timeout = timeout

    def run_sync(self, actor_input: dict[str, Any], *, memory_mb: int = 256) -> list[dict[str, Any]]:
        url = f"{APIFY_API_BASE}/acts/{ACTOR_ID}/run-sync-get-dataset-items?{urllib.parse.urlencode({'token': self.apify_token, 'memory': memory_mb})}"
        req = urllib.request.Request(
            url,
            data=json.dumps(actor_input).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Apify API HTTP {exc.code}: {detail[:300]}") from exc

    def search_products(
        self,
        *,
        keywords: list[str] | None = None,
        sort_by: str = "relevancy",
        official_store_only: bool = False,
        min_price: int | None = None,
        max_price: int | None = None,
        min_rating: float | None = None,
        max_items: int = 20,
    ) -> list[dict[str, Any]]:
        payload: dict[str, Any] = {
            "mode": "search_products",
            "keywords": keywords or ["skintific"],
            "sortBy": sort_by,
            "officialStoreOnly": official_store_only,
            "maxItems": max_items,
        }
        if min_price is not None:
            payload["minPrice"] = min_price
        if max_price is not None:
            payload["maxPrice"] = max_price
        if min_rating is not None:
            payload["minRating"] = min_rating
        return self.run_sync(payload)

    def get_product_detail(self, product_urls: list[str]) -> list[dict[str, Any]]:
        return self.run_sync({"mode": "product_detail", "productUrls": product_urls})

    def get_shop_products(self, shops: list[str], *, sort_by: str = "most_sold", max_items: int = 25) -> list[dict[str, Any]]:
        return self.run_sync({"mode": "shop_products", "shopUrls": shops, "sortBy": sort_by, "maxItems": max_items})

    def get_product_reviews(self, product_urls: list[str], *, review_sort: str = "helpful", max_items: int = 30) -> list[dict[str, Any]]:
        return self.run_sync({"mode": "product_reviews", "productUrls": product_urls, "reviewSort": review_sort, "maxItems": max_items})
