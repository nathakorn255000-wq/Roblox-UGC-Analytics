"""Load the three hand-transcribed CSV files and validate them before analysis."""
from pathlib import Path
import csv
import math
from datetime import date

DATA_DIR = Path(__file__).parent / "data"

def read_csv(filename, directory=DATA_DIR):
    """Read CSV as dictionaries; a blank field is a validation error."""
    with (Path(directory) / filename).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or any(not isinstance(value, str) or not value.strip() for row in rows for value in row.values()):
        raise ValueError(f"Missing value or empty file: {filename}")
    return rows

def number(value, integer=False, nonnegative=False):
    """Convert text to a finite number; reject invalid values instead of imputing."""
    try:
        result = int(value) if integer else float(value)
    except (ValueError, TypeError) as exc:
        raise ValueError(f"Invalid number: {value}") from exc
    if not math.isfinite(result) or (nonnegative and result < 0):
        raise ValueError(f"Invalid numeric range: {value}")
    return result

def load_data(directory=DATA_DIR):
    """Return overview dict, known product rows, and Miku country rows."""
    overview = read_csv("business_overview.csv", directory)
    if len(overview) != 1:
        raise ValueError("Expected exactly one overview row")
    overview = overview[0]
    for key in ("total_revenue", "total_sales", "listed_products", "community_visits", "unique_community_visitors"):
        overview[key] = number(overview[key], integer=True, nonnegative=True)
    for key in ("revenue_change_pct", "sales_change_pct", "community_visits_change_pct", "unique_visitors_change_pct"):
        overview[key] = number(overview[key])
    products = read_csv("product_sales.csv", directory)
    for row in products:
        for key in ("units_sold", "revenue_robux"):
            row[key] = number(row[key], integer=True, nonnegative=True)
        for key in ("sales_growth_pct", "revenue_growth_pct"):
            row[key] = number(row[key])
        date.fromisoformat(row["created_date"])
    countries = read_csv("country_distribution.csv", directory)
    for row in countries:
        row["percentage"] = number(row["percentage"], nonnegative=True)
        if row["percentage"] > 100 or row["product"] != "Miku":
            raise ValueError("Invalid country percentage or scope")
    if len({p["product"] for p in products}) != len(products):
        raise ValueError("Duplicate product")
    if len({c["iso3"] for c in countries}) != len(countries):
        raise ValueError("Duplicate country")
    if len(products) > overview["listed_products"] or sum(p["revenue_robux"] for p in products) > overview["total_revenue"] or sum(p["units_sold"] for p in products) > overview["total_sales"]:
        raise ValueError("Known product totals exceed business totals")
    if sum(c["percentage"] for c in countries) > 100.05:
        raise ValueError("Country percentages exceed 100%")
    if overview["unique_community_visitors"] > overview["community_visits"]:
        raise ValueError("Unique visitors exceed visits")
    if not overview["total_sales"] or not overview["total_revenue"]:
        raise ValueError("Business totals must be positive")
    if max(products, key=lambda p: p["units_sold"])["product"] != overview["best_selling_product"]:
        raise ValueError("Best-selling product inconsistent")
    return overview, products, countries

def load_frames(directory=DATA_DIR):
    """Pandas DataFrames are convenient for table filtering and display."""
    import pandas as pd
    overview, products, countries = load_data(directory)
    frames = [pd.DataFrame([overview]), pd.DataFrame(products), pd.DataFrame(countries)]
    if any(frame.isna().any().any() for frame in frames):
        raise ValueError("Unexpected missing data")
    return tuple(frames)


