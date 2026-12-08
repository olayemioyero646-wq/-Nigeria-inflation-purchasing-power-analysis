import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File paths
input_file = Path("data/processed/cpi_inflation_rates.csv")
output_dir = Path("visuals")
output_dir.mkdir(parents=True, exist_ok=True)

# Load inflation data
df = pd.read_csv(input_file, parse_dates=["date"])

# Select key inflation measures
selected_measures = [
    "All Items",
    "Food",
    "Core Index"
]

analysis = df[df["measure"].isin(selected_measures)].copy()

# Extract year-on-year inflation rates
yoy_data = analysis.pivot(
    index="date",
    columns="measure",
    values="yoy_inflation_pct"
)

# Save selected inflation data
yoy_data.to_csv("data/processed/key_inflation_trends.csv")

# Plot inflation trends
plt.figure(figsize=(14, 7))

for measure in selected_measures:
    plt.plot(
        yoy_data.index,
        yoy_data[measure],
        label=measure,
        linewidth=2
    )

plt.title(
    "Nigeria's Inflation Trends: Headline, Food and Core",
    fontsize=14
)
plt.xlabel("Year")
plt.ylabel("Year-on-Year Inflation Rate (%)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save chart
plt.savefig(
    output_dir / "headline_food_core_inflation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Summary statistics
print("=" * 65)
print("KEY INFLATION TRENDS ANALYSIS")
print("=" * 65)

print("\nLATEST AVAILABLE INFLATION RATES")
print("-" * 65)

for measure in selected_measures:
    latest = analysis[
        (analysis["measure"] == measure) &
        (analysis["yoy_inflation_pct"].notna())
    ].sort_values("date").iloc[-1]

    print(
        f"{measure}: {latest['yoy_inflation_pct']:.2f}% "
        f"({latest['date']:%B %Y})"
    )

print("\nAVERAGE YEAR-ON-YEAR INFLATION")
print("-" * 65)

print(
    analysis.groupby("measure")["yoy_inflation_pct"]
    .mean()
    .round(2)
    .to_string()
)

print("\nOUTPUT FILES")
print("data/processed/key_inflation_trends.csv")
print("visuals/headline_food_core_inflation.png")