"""Generate charts from the cleaned product catalogue."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def make_charts(input_path="data/processed/cleaned_products.csv",
                output_dir="outputs/charts"):
    df = pd.read_csv(input_path)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 1. Product price distribution
    plt.figure(figsize=(9, 5))
    sns.histplot(df["price"], bins=25, kde=True)
    plt.title("Distribution of Product Prices")
    plt.xlabel("Price (£)")
    plt.ylabel("Number of Products")
    plt.tight_layout()
    plt.savefig(out / "01_price_distribution.png", dpi=160)
    plt.close()

    # 2. Rating distribution
    plt.figure(figsize=(8, 5))
    order = sorted(df["rating"].dropna().unique())
    sns.countplot(data=df, x="rating", order=order)
    plt.title("Products by Star Rating")
    plt.xlabel("Rating (out of 5)")
    plt.ylabel("Number of Products")
    plt.tight_layout()
    plt.savefig(out / "02_rating_distribution.png", dpi=160)
    plt.close()

    # 3. Availability
    plt.figure(figsize=(7, 5))
    availability = df["availability_status"].value_counts()
    plt.pie(availability.values, labels=availability.index, autopct="%1.1f%%",
            startangle=90)
    plt.title("Catalogue Availability")
    plt.tight_layout()
    plt.savefig(out / "03_availability.png", dpi=160)
    plt.close()

    # 4. Highest-priced products
    top = df.nlargest(10, "price").sort_values("price")
    plt.figure(figsize=(10, 6))
    sns.barplot(data=top, x="price", y="product_name")
    plt.title("10 Highest-Priced Products")
    plt.xlabel("Price (£)")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig(out / "04_top_10_prices.png", dpi=160)
    plt.close()

    # 5. Price by rating
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="rating", y="price")
    plt.title("Product Price Spread by Star Rating")
    plt.xlabel("Rating (out of 5)")
    plt.ylabel("Price (£)")
    plt.tight_layout()
    plt.savefig(out / "05_price_by_rating.png", dpi=160)
    plt.close()

    print(f"Created 5 charts in {out.resolve()}")


if __name__ == "__main__":
    make_charts()
