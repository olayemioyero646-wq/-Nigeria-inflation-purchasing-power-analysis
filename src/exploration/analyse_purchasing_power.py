import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Configuration
input_file = Path("data/processed/cpi_inflation_rates.csv")
output_file = Path("data/processed/purchasing_power_analysis.csv")

output_dir = Path("visuals")
output_dir.mkdir(parents=True, exist_ok=True)

fixed_amount = 10000

selected_measures = [
    "All Items",
    "Food",
    "Core Index"
]

# Load CPI data
df = pd.read_csv(input_file, parse_dates=["date"])

# Filter selected measures
df = df[df["measure"].isin(selected_measures)].copy()

# Sort observations
df = df.sort_values(["measure", "date"])

# Calculate purchasing power relative to January 1995
results = []

for measure in selected_measures:

    series = df[df["measure"] == measure].copy()

    # Identify baseline CPI value
    baseline = series.iloc[0]["index_value"]
    baseline_date = series.iloc[0]["date"]

    # Calculate purchasing power index
    series["purchasing_power_index"] = (
        baseline / series["index_value"]
    ) * 100

    # Calculate equivalent purchasing power of fixed amount
    series["equivalent_value"] = (
        fixed_amount * baseline / series["index_value"]
    )

    series["baseline_date"] = baseline_date

    results.append(series)

# Combine results
purchasing_power = pd.concat(results, ignore_index=True)

# Save analysis
purchasing_power.to_csv(output_file, index=False)

# Prepare chart data
chart_data = purchasing_power.pivot(
    index="date",
    columns="measure",
    values="equivalent_value"
)

# Generate chart
plt.figure(figsize=(14, 7))

for measure in selected_measures:
    plt.plot(
        chart_data.index,
        chart_data[measure],
        label=measure,
        linewidth=2
    )

plt.title(
    "Purchasing Power of ₦10,000: January 1995–October 2026",
    fontsize=14
)

plt.xlabel("Year")
plt.ylabel("Equivalent Value in January 1995 Naira (₦)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    output_dir / "purchasing_power_trends.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Latest results
print("=" * 65)
print("PURCHASING POWER ANALYSIS")
print("=" * 65)

print(f"\nFixed nominal amount: ₦{fixed_amount:,}")
print(f"Baseline period: January 1995")

print("\nLATEST PURCHASING POWER ESTIMATES")
print("-" * 65)

for measure in selected_measures:

    latest = purchasing_power[
        purchasing_power["measure"] == measure
    ].iloc[-1]

    print(
        f"{measure}: ₦{latest['equivalent_value']:,.2f} "
        f"({latest['date']:%B %Y})"
    )

print("\nOUTPUT FILES")
print(output_file)
print("visuals/purchasing_power_trends.png")