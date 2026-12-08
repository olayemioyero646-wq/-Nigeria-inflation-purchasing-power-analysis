import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File paths
input_file = Path("data/processed/cpi_inflation_rates.csv")
output_dir = Path("visuals")
output_dir.mkdir(parents=True, exist_ok=True)

# Load inflation data
df = pd.read_csv(input_file, parse_dates=["date"])

# Select expenditure categories
categories = [
    "Food and Non-Alcoholic Beverages",
    "Alcoholic Beverages, Tobacco and Narcotics",
    "Clothing and Footwear",
    "Housing, Water, Electricity, Gas and Other Fuels",
    "Furnishings, Household Equipment and Routine Household Maintenance",
    "Health",
    "Transport",
    "Information and Communication",
    "Recreation, Sport and Culture",
    "Education Services",
    "Restaurants and Accommodation Services",
    "Insurance and Financial Services",
    "Personal Care, Social Protection and Miscellaneous Goods and Services"
]

# Filter October 2026 observations
target_date = pd.Timestamp("2026-10-01")

comparison = df[
    (df["date"] == target_date) &
    (df["measure"].isin(categories))
][["measure", "yoy_inflation_pct"]].copy()

# Check category coverage
missing_categories = set(categories) - set(comparison["measure"])

if missing_categories:
    raise ValueError(
        f"Missing categories for October 2026: {missing_categories}"
    )

# Sort categories by inflation rate
comparison = comparison.sort_values(
    "yoy_inflation_pct",
    ascending=True
)

# Save comparison data
comparison.to_csv(
    "data/processed/category_inflation_october_2026.csv",
    index=False
)

# Generate horizontal bar chart
plt.figure(figsize=(12, 8))

plt.barh(
    comparison["measure"],
    comparison["yoy_inflation_pct"]
)

plt.title(
    "Nigeria: Year-on-Year Inflation by Expenditure Category "
    "(October 2026)",
    fontsize=14
)

plt.xlabel("Year-on-Year Inflation Rate (%)")
plt.ylabel("Expenditure Category")
plt.grid(axis="x", alpha=0.3)

plt.tight_layout()

plt.savefig(
    output_dir / "category_inflation_october_2026.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Display results
print("=" * 65)
print("EXPENDITURE CATEGORY INFLATION ANALYSIS")
print("=" * 65)

print("\nOCTOBER 2026 YEAR-ON-YEAR INFLATION")
print("-" * 65)

print(comparison.to_string(index=False))

print("\nOUTPUT FILES")
print("data/processed/category_inflation_october_2026.csv")
print("visuals/category_inflation_october_2026.png")