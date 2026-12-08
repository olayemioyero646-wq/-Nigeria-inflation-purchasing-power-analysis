import pandas as pd
from pathlib import Path

# Historical statutory minimum wage rates.
# Dates represent monthly assignment periods, not exact legal commencement dates.
wage_data = {
    "effective_month": [
        "2011-03-01",
        "2019-04-01",
        "2024-07-01"
    ],
    "monthly_minimum_wage": [
        18000,
        30000,
        70000
    ]
}

df = pd.DataFrame(wage_data)

df["effective_month"] = pd.to_datetime(df["effective_month"])

output_file = Path(
    "data/processed/national_minimum_wage.csv"
)

df.to_csv(output_file, index=False)

print("=" * 55)
print("HISTORICAL MINIMUM WAGE DATASET")
print("=" * 55)

print(df.to_string(index=False))

print(f"\nSaved to: {output_file}")