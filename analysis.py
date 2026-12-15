"""Descriptive analytics. No forecasting or imputation of unseen products."""
import numpy as np
from data_loader import load_data

def ratio(numerator, denominator):
    """Return a ratio in percent, or None if denominator is zero."""
    return 100 * numerator / denominator if denominator else None

def product_metrics(overview, products):
    """Add computed fields without altering the verified source records."""
    results = []
    for product in products:
        row = dict(product)
        row["revenue_share_pct"] = ratio(row["revenue_robux"], overview["total_revenue"])
        row["sales_share_pct"] = ratio(row["units_sold"], overview["total_sales"])
        row["avg_revenue_per_sale"] = row["revenue_robux"] / row["units_sold"] if row["units_sold"] else None
        results.append(row)
    rankings = sorted(results, key=lambda p: p["sales_growth_pct"], reverse=True)
    for rank, row in enumerate(rankings, 1):
        row["growth_rank"] = rank
    return sorted(results, key=lambda p: p["revenue_robux"], reverse=True)

def rank_products(products, field):
    return sorted(products, key=lambda p: p[field], reverse=True)

def summarize(overview, products, countries):
    rows = product_metrics(overview, products)
    known_revenue = sum(p["revenue_robux"] for p in rows)
    known_sales = sum(p["units_sold"] for p in rows)
    country_shares = np.array([c["percentage"] for c in countries], dtype=float)
    # Other is only the aggregate residual, never estimated individual sales.
    return {
        "known_revenue": known_revenue,
        "known_sales": known_sales,
        "other_revenue": overview["total_revenue"] - known_revenue,
        "other_sales": overview["total_sales"] - known_sales,
        "unknown_products": overview["listed_products"] - len(rows),
        "known_revenue_share": ratio(known_revenue, overview["total_revenue"]),
        "miku_revenue_share": next(p["revenue_share_pct"] for p in rows if p["product"] == "Miku"),
        "top3_revenue_share": ratio(sum(p["revenue_robux"] for p in rows[:3]), overview["total_revenue"]),
        "avg_revenue_per_sale": overview["total_revenue"] / overview["total_sales"],
        "known_country_share": float(country_shares.sum()),
        "other_country_share": max(0.0, 100 - float(country_shares.sum())),
        "top3_country_share": float(np.sort(country_shares)[-3:].sum()),
        "visits_per_unique": overview["community_visits"] / overview["unique_community_visitors"] if overview["unique_community_visitors"] else None,
    }

def distribution(overview, products):
    rows = product_metrics(overview, products)
    labels = [p["product"] for p in rows] + ["Other products (aggregate)"]
    values = [p["revenue_robux"] for p in rows] + [overview["total_revenue"] - sum(p["revenue_robux"] for p in rows)]
    return labels, values

if __name__ == "__main__":
    overview, products, countries = load_data()
    for key, value in summarize(overview, products, countries).items():
        print(key, round(value, 2) if isinstance(value, float) else value)


