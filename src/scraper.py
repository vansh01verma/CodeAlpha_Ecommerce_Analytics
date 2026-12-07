"""Collect product listing data from Books to Scrape, a demo site for web scraping."""
from __future__ import annotations

import argparse
import time
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; CodeAlphaStudentAnalytics/1.0; educational project)"
}


def scrape_catalogue(max_pages: int | None = None, delay: float = 0.25) -> pd.DataFrame:
    """Scrape paginated product listings. max_pages=None means follow all pages."""
    session = requests.Session()
    session.headers.update(HEADERS)
    next_url = BASE_URL
    records = []
    page_number = 0

    while next_url:
        if max_pages is not None and page_number >= max_pages:
            break

        response = session.get(next_url, timeout=(10, 45))
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        products = soup.select("article.product_pod")

        if not products:
            raise RuntimeError(f"No product cards found on page: {next_url}")

        for product in products:
            title_link = product.select_one("h3 a")
            price_tag = product.select_one(".price_color")
            availability_tag = product.select_one(".availability")
            rating_tag = product.select_one("p.star-rating")

            if not all([title_link, price_tag, availability_tag, rating_tag]):
                continue

            rating_class = next(
                (name for name in rating_tag.get("class", []) if name in RATING_MAP),
                None,
            )
            product_href = title_link.get("href", "")
            records.append({
                "product_name": title_link.get("title") or title_link.get_text(strip=True),
                "price": price_tag.get_text(strip=True),
                "rating": RATING_MAP.get(rating_class),
                "availability": " ".join(availability_tag.stripped_strings),
                "product_url": urljoin(next_url, product_href),
                "source_page": page_number + 1,
            })

        page_number += 1
        next_link = soup.select_one("li.next a")
        next_url = urljoin(next_url, next_link["href"]) if next_link else None
        if next_url and delay:
            time.sleep(delay)

    df = pd.DataFrame(records)
    if df.empty:
        raise RuntimeError("The scraper did not collect any products.")
    return df.drop_duplicates(subset=["product_url"]).reset_index(drop=True)


def main():
    parser = argparse.ArgumentParser(description="Scrape the Books to Scrape demo catalogue.")
    parser.add_argument("--max-pages", type=int, default=None,
                        help="Optional page limit for a quick test; default scrapes all pages.")
    parser.add_argument("--delay", type=float, default=0.25,
                        help="Delay in seconds between pages (default: 0.25).")
    parser.add_argument("--output", default="data/raw/ecommerce_products.csv")
    args = parser.parse_args()

    df = scrape_catalogue(max_pages=args.max_pages, delay=args.delay)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False, encoding="utf-8")
    print(f"Scraped {len(df)} unique products across {df['source_page'].nunique()} page(s).")
    print(f"Saved: {output.resolve()}")
    print(df.head(5).to_string(index=False))


if __name__ == "__main__":
    main()
