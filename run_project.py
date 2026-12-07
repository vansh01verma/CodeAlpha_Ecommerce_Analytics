"""Run the complete CodeAlpha e-commerce analytics workflow."""
import argparse
from pathlib import Path

from src.scraper import scrape_catalogue
from src.analysis import load_and_clean, create_analysis
from src.visualizations import make_charts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-pages", type=int, default=None,
                        help="Limit pages for a quick test; omit to scrape the full catalogue.")
    args = parser.parse_args()

    Path("data/raw").mkdir(parents=True, exist_ok=True)
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    Path("outputs/reports").mkdir(parents=True, exist_ok=True)
    Path("outputs/charts").mkdir(parents=True, exist_ok=True)

    print("\n[1/3] Scraping product catalogue...")
    raw = scrape_catalogue(max_pages=args.max_pages)
    raw.to_csv("data/raw/ecommerce_products.csv", index=False, encoding="utf-8")
    print(f"Saved {len(raw)} products.")

    print("\n[2/3] Cleaning data and performing EDA...")
    clean = load_and_clean()
    summary = create_analysis(clean)
    print(f"Average price: £{summary['average_price_gbp']}")
    print(f"Average rating: {summary['average_rating']}/5")

    print("\n[3/3] Generating visualizations...")
    make_charts()

    print("\nSUCCESS — project pipeline completed.")
    print("Check data/raw, data/processed, outputs/charts and outputs/reports.")


if __name__ == "__main__":
    main()
