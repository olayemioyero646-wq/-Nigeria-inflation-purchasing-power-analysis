
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File paths
wage_file = Path("data/processed/national_minimum_wage.csv")
cpi_file = Path("data/processed/national_cpi_long.csv")

output_file = Path("data/processed/real_minimum_wage.csv")

output_dir = Path("visuals")
output_dir.mkdir(parents=True, exist_ok=True)

# Load datasets
wages = pd.read_csv(
    wage_file,
    parse_dates=["effective_month"]
)

cpi = pd.read_csv(
    cpi_file,
    parse_dates=["date"]
)

# Select headline CPI
cpi = cpi[cpi["measure"] == "All Items"][
    ["date", "index_value"]
].copy()

# Sort datasets
wages = wages.sort_values("effective_month")
cpi = cpi.sort_values("date")

# Create monthly wage timeline
monthly_dates = pd.date_range(
    start="2011-03-01",
    end=cpi["date"].max(),
    freq="MS"
)

monthly = pd.DataFrame({"date": monthly_dates})

# Apply statutory wage rates by effective month
monthly = pd.merge_asof(
    monthly.sort_values("date"),
    wages.sort_values("effective_month"),
    left_on="date",
    right_on="effective_month",
    direction="backward"
)

# Merge CPI data
monthly = monthly.merge(
    cpi,
    on="date",
    how="left"
)

# Validate observations
if monthly["monthly_minimum_wage"].isna().any():
    raise ValueError("Some months have no applicable minimum wage.")

if monthly["index_value"].isna().any():
    raise ValueError("Some months have missing CPI observations.")

# March 2011 baseline
baseline_cpi = monthly.iloc[0]["index_value"]

# Calculate inflation-adjusted minimum wage
monthly["real_minimum_wage"] = (
    monthly["monthly_minimum_wage"]
    * baseline_cpi
    / monthly["index_value"]
)

# Calculate purchasing power index
monthly["purchasing_power_index"] = (
    monthly["real_minimum_wage"]
    / monthly.iloc[0]["real_minimum_wage"]
) * 100

# Calculate cumulative purchasing power change
monthly["purchasing_power_change_pct"] = (
    monthly["purchasing_power_index"] - 100
)

# Save results
monthly.to_csv(output_file, index=False)

# Plot nominal and real minimum wage
plt.figure(figsize=(14, 7))

plt.plot(
    monthly["date"],
    monthly["monthly_minimum_wage"],
    label="Nominal Minimum Wage",
    linewidth=2
)

plt.plot(
    monthly["date"],
    monthly["real_minimum_wage"],
    label="Real Minimum Wage (March 2011 Naira)",
    linewidth=2
)

plt.title(
    "Nigeria: Nominal vs Real Minimum Wage (2011–2026)",
    fontsize=14
)

plt.xlabel("Year")
plt.ylabel("Monthly Wage (₦)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    output_dir / "nominal_vs_real_minimum_wage.png",
    dpi=300,
    bbox_inches="tight"
)


# Display results
print("REAL MINIMUM WAGE ANALYSIS COMPLETE")
print(f"Observations: {len(monthly)}")
print(f"Latest month: {monthly['date'].max():%B %Y}")
print(
    f"Latest nominal wage: "
    f"₦{monthly.iloc[-1]['monthly_minimum_wage']:,.2f}"
)
print(
    f"Latest real wage: "
    f"₦{monthly.iloc[-1]['real_minimum_wage']:,.2f}"
)
print(
    f"Purchasing power change: "
    f"{monthly.iloc[-1]['purchasing_power_change_pct']:.2f}%"
)

print(f"\nSaved: {output_file}")
print("Chart: visuals/nominal_vs_real_minimum_wage.png")