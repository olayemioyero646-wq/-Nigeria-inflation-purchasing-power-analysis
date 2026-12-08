import pandas as pd
from pathlib import Path

# File paths
input_file = Path("data/processed/national_cpi_long.csv")
output_file = Path("data/processed/cpi_inflation_rates.csv")

# Load processed CPI data
df = pd.read_csv(input_file, parse_dates=["date"])

# Sort observations chronologically within each measure
df = df.sort_values(["measure", "date"]).copy()

# Validate monthly continuity for each measure
for measure, group in df.groupby("measure"):
    expected_dates = pd.date_range(
        start=group["date"].min(),
        end=group["date"].max(),
        freq="MS"
    )

    actual_dates = pd.DatetimeIndex(group["date"])

    if not actual_dates.equals(expected_dates):
        missing_dates = expected_dates.difference(actual_dates)

        raise ValueError(
            f"Missing monthly observations for {measure}: "
            f"{missing_dates[:5].tolist()}"
        )

# Calculate inflation rates
grouped = df.groupby("measure")

df["mom_inflation_pct"] = (
    grouped["index_value"].pct_change(periods=1, fill_method=None) * 100
)

df["yoy_inflation_pct"] = (
    grouped["index_value"].pct_change(periods=12, fill_method=None) * 100
)

# Save results
df.to_csv(output_file, index=False)

# Summary report
print("=" * 65)
print("CPI INFLATION RATE CALCULATION COMPLETE")
print("=" * 65)

print(f"Total records: {len(df):,}")
print(f"Unique measures: {df['measure'].nunique()}")
print(f"First observation: {df['date'].min():%B %Y}")
print(f"Last observation: {df['date'].max():%B %Y}")

print("\nNON-MISSING INFLATION RATE RECORDS")
print("-" * 65)

summary = df.groupby("measure").agg(
    total_records=("date", "count"),
    mom_records=("mom_inflation_pct", "count"),
    yoy_records=("yoy_inflation_pct", "count")
)

print(summary.to_string())

print("\nOUTPUT FILE")
print(output_file)