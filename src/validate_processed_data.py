import pandas as pd
import numpy as np
from pathlib import Path

# Load processed dataset
file_path = Path("data/processed/national_cpi_long.csv")
df = pd.read_csv(file_path, parse_dates=["date"])

print("=" * 70)
print("PROCESSED CPI DATA QUALITY REPORT")
print("=" * 70)

# 1. Dataset structure
print("\n1. DATASET STRUCTURE")
print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns)}")
print(f"Measures: {df['measure'].nunique()}")
print(f"Date range: {df['date'].min()} to {df['date'].max()}")

# 2. Missing values
print("\n2. MISSING VALUES")
print(df.isna().sum())

# 3. Duplicate records
keys = [
    "date",
    "geography_level",
    "geography_name",
    "measure"
]

duplicates = df.duplicated(subset=keys).sum()
print(f"\n3. DUPLICATE RECORDS: {duplicates}")

# 4. Numeric integrity
print("\n4. NUMERIC INTEGRITY")
print(f"Numeric index values: {pd.api.types.is_numeric_dtype(df['index_value'])}")
print(f"Non-finite values: {(~np.isfinite(df['index_value'])).sum()}")
print(f"Non-positive values: {(df['index_value'] <= 0).sum()}")

# 4B. INVESTIGATE NON-POSITIVE INDEX VALUES
print("\n4B. NON-POSITIVE VALUE INVESTIGATION")

invalid = df[df["index_value"] <= 0].copy()

print(f"Total non-positive values: {len(invalid)}")

print("\nBREAKDOWN BY MEASURE")
print(invalid.groupby("measure").size().to_string())

print("\nBREAKDOWN BY SOURCE")
print(invalid.groupby("source_sheet").size().to_string())

print("\nBREAKDOWN BY YEAR")
print(invalid.groupby(invalid["date"].dt.year).size().to_string())

print("\nFIRST 30 NON-POSITIVE RECORDS")
print(invalid.head(30).to_string(index=False))

# 5. Date coverage by measure
print("\n5. MEASURE COVERAGE")

coverage = (
    df.groupby("measure")
    .agg(
        observations=("index_value", "count"),
        first_date=("date", "min"),
        last_date=("date", "max")
    )
    .sort_values("measure")
)

print(coverage.to_string())

# 6. Source consistency
print("\n6. SOURCE DISTRIBUTION")
print(df["source_sheet"].value_counts())

print("\n7. INDEX BASE")
print(df["index_base_year"].value_counts())

# 8. Save coverage report
coverage.to_csv(
    "data/processed/cpi_coverage_report.csv"
)

print("\nCoverage report saved.")
print("=" * 70)