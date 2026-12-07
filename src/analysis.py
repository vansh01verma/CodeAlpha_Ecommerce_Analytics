
"""Clean scraped product data and produce descriptive analysis and insights."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd


def load_and_clean(input_path="data/raw/ecommerce_products.csv"):

    df = pd.read_csv(input_path)

    required = {
        "product_name",
        "price",
        "rating",
        "availability",
        "product_url"
    }

    missing = required - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    # Remove duplicate products
    df = df.drop_duplicates(subset=["product_url"]).copy()

    # Extract numeric prices, handling currency symbols
    df["price"] = pd.to_numeric(
        df["price"].astype(str)
        .str.replace(",", "", regex=False)
        .str.extract(r"(\d+(?:\.\d+)?)", expand=False),
        errors="coerce"
    )

    # Convert ratings to numeric
    df["rating"] = pd.to_numeric(
        df["rating"], errors="coerce"
    )

    # Identify product availability
    df["availability_status"] = np.where(
        df["availability"].fillna("").str.contains(
            "In stock", case=False
        ),
        "In stock",
        "Out of stock"
    )

    df["product_name"] = df["product_name"].astype(str).str.strip()

    # Remove invalid records
    df = df.dropna(
        subset=["product_name", "price", "rating"]
    )

    df = df[
        (df["price"] >= 0) &
        (df["rating"].between(1, 5))
    ]

    if df.empty:
        raise ValueError(
            "No valid products found. Check the raw CSV."
        )

    print(f"Successfully cleaned {len(df)} products.")

    return df.reset_index(drop=True)


def create_analysis(df, output_dir="outputs/reports"):

    if df.empty:
        raise ValueError("Dataset is empty.")

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    Path("data/processed").mkdir(
        parents=True, exist_ok=True
    )

    summary = {
        "total_products": int(len(df)),
        "average_price_gbp": round(float(df["price"].mean()), 2),
        "median_price_gbp": round(float(df["price"].median()), 2),
        "minimum_price_gbp": round(float(df["price"].min()), 2),
        "maximum_price_gbp": round(float(df["price"].max()), 2),
        "average_rating": round(float(df["rating"].mean()), 2),
        "in_stock_products": int(
            (df["availability_status"] == "In stock").sum()
        ),
        "out_of_stock_products": int(
            (df["availability_status"] == "Out of stock").sum()
        ),
        "missing_values_after_cleaning": int(
            df.isna().sum().sum()
        ),
    }

    summary["in_stock_percentage"] = round(
        summary["in_stock_products"] /
        max(summary["total_products"], 1) * 100,
        2
    )

    # Rating distribution
    rating_counts = df["rating"].value_counts().sort_index()

    rating_counts.index = rating_counts.index.astype(int)

    rating_counts.rename_axis(
        "rating_stars"
    ).reset_index(
        name="product_count"
    ).to_csv(
        "data/processed/rating_distribution.csv",
        index=False
    )

    # Save cleaned dataset
    df.to_csv(
        "data/processed/cleaned_products.csv",
        index=False
    )

    # Highest and lowest priced products
    expensive = df.nlargest(10, "price")[
        ["product_name", "price", "rating"]
    ]

    affordable = df.nsmallest(10, "price")[
        ["product_name", "price", "rating"]
    ]

    insights = [
        f"Total products analyzed: {summary['total_products']}",
        f"Average price: £{summary['average_price_gbp']:.2f}",
        f"Median price: £{summary['median_price_gbp']:.2f}",
        f"Average rating: {summary['average_rating']}/5",
        f"In-stock products: {summary['in_stock_percentage']}%",
        f"Minimum price: £{summary['minimum_price_gbp']:.2f}",
        f"Maximum price: £{summary['maximum_price_gbp']:.2f}",
    ]

    # Save summary
    (out / "summary.json").write_text(
        json.dumps(summary, indent=4),
        encoding="utf-8"
    )

    # Save key findings
    (out / "key_insights.txt").write_text(
        "E-COMMERCE DATA ANALYSIS\n"
        "=======================\n\n" +
        "\n".join(f"- {item}" for item in insights) +
        "\n\nSource: Books to Scrape demo catalogue.\n"
        "These are product catalogue findings, not actual sales data.\n",
        encoding="utf-8"
    )

    expensive.to_csv(
        out / "top_10_highest_price.csv",
        index=False
    )

    affordable.to_csv(
        out / "top_10_lowest_price.csv",
        index=False
    )

    return summary


def main():

    df = load_and_clean()

    summary = create_analysis(df)

    print("\nEXPLORATORY DATA ANALYSIS RESULTS")
    print("================================")

    for key, value in summary.items():
        print(f"{key}: {value}")

    print("\nEDA completed successfully!")


if __name__ == "__main__":
    main()
