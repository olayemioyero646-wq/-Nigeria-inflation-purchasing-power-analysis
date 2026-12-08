
import pandas as pd
import numpy as np
from pathlib import Path


# ==================================================
# 1. PROJECT PATHS
# ==================================================

workbook = Path(
    "data/raw/nbs_cpi/2026/cpi_1New_October2026.xlsx"
)

output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "national_cpi_long.csv"


# ==================================================
# 2. MEASURE MAPPINGS
# ==================================================

main_columns = {
    2: "All Items",
    3: "All Items Less Farm Produce",
    4: "Core Index",
    5: "Imported Food",
    6: "Food",
    7: "Farm Produce",
    8: "Energy",
    9: "Services",
    10: "Goods",
    11: "All Items Less Food",
    12: "All Items Less Food and Non-Alcoholic Beverages",
    13: "Housing Rent",
    14: "Food and Non-Alcoholic Beverages",
    15: "Alcoholic Beverages, Tobacco and Narcotics",
    16: "Clothing and Footwear",
    17: "Housing, Water, Electricity, Gas and Other Fuels",
    18: "Furnishings, Household Equipment and Routine Household Maintenance",
    19: "Health",
    20: "Transport",
    21: "Information and Communication",
    22: "Recreation, Sport and Culture",
    23: "Education Services",
    24: "Restaurants and Accommodation Services",
    25: "Insurance and Financial Services",
    26: "Personal Care, Social Protection and Miscellaneous Goods and Services",
}


historical_columns = {
    3: "All Items",
    5: "All Items Less Farm Produce",
    7: "Core Index",
    9: "Imported Food",
    11: "Food",
    12: "Farm Produce",
    13: "Energy",
    14: "Services",
    15: "Goods",
    17: "Food and Non-Alcoholic Beverages",
    19: "Alcoholic Beverages, Tobacco and Narcotics",
    21: "Clothing and Footwear",
    23: "Housing, Water, Electricity, Gas and Other Fuels",
    25: "Furnishings, Household Equipment and Routine Household Maintenance",
    27: "Health",
    29: "Transport",
    31: "Information and Communication",
    33: "Recreation, Sport and Culture",
    35: "Education Services",
    37: "Restaurants and Accommodation Services",
    38: "Insurance and Financial Services",
    40: "Personal Care, Social Protection and Miscellaneous Goods and Services",
}


# Historical categories with confirmed zero-value placeholders
# from January 1995 through September 2001.

historical_zero_measures = [
    "Education Services",
    "Information and Communication",
    "Restaurants and Accommodation Services",
]


# ==================================================
# 3. DATE PARSING FUNCTION
# ==================================================

def parse_dates(data, year_column, month_column):

    years = pd.to_numeric(
        data.iloc[:, year_column],
        errors="coerce"
    ).ffill()

    months = (
        data.iloc[:, month_column]
        .astype("string")
        .str.strip()
        .str[:3]
    )

    month_numbers = pd.to_datetime(
        months,
        format="%b",
        errors="coerce"
    ).dt.month

    dates = pd.to_datetime(
        {
            "year": years,
            "month": month_numbers,
            "day": 1
        },
        errors="coerce"
    )

    return dates


# ==================================================
# 4. LOAD WORKBOOKS
# ==================================================

historical = pd.read_excel(
    workbook,
    sheet_name="Table2 (2)",
    header=None
)

recent = pd.read_excel(
    workbook,
    sheet_name="Table2",
    header=None
)


# ==================================================
# 5. HISTORICAL DATA
# JANUARY 1995 - DECEMBER 2022
# ==================================================

historical_data = historical.iloc[3:339].copy()

historical_dates = parse_dates(
    historical_data,
    year_column=0,
    month_column=1
)

if historical_dates.isna().any():
    raise ValueError(
        f"Historical date parsing failed for "
        f"{historical_dates.isna().sum()} rows."
    )

if len(historical_data) != 336:
    raise ValueError(
        f"Expected 336 historical rows, "
        f"found {len(historical_data)}."
    )

if historical_dates.min() != pd.Timestamp("1995-01-01"):
    raise ValueError("Historical starting date is incorrect.")

if historical_dates.max() != pd.Timestamp("2022-12-01"):
    raise ValueError("Historical ending date is incorrect.")


# ==================================================
# 6. IMPORTED FOOD COVERAGE
# ==================================================

raw_window = historical.iloc[3:363].copy()

raw_imported_food = pd.to_numeric(
    raw_window.iloc[:, 8],
    errors="coerce"
)

raw_dates = parse_dates(
    raw_window,
    year_column=0,
    month_column=1
)

valid_raw_dates = raw_dates[
    raw_imported_food.notna()
]

if valid_raw_dates.empty:
    raise ValueError(
        "Could not identify original Imported Food coverage."
    )

first_valid_raw_date = valid_raw_dates.min()

print(
    "Original Imported Food series begins:",
    first_valid_raw_date.strftime("%B %Y")
)


# ==================================================
# 7. EXTRACT HISTORICAL RECORDS
# ==================================================

historical_records = []

cleaning_summary = {}

for column, measure in historical_columns.items():

    values = pd.to_numeric(
        historical_data.iloc[:, column],
        errors="coerce"
    ).copy()

    # Imported Food provenance restriction
    if measure == "Imported Food":

        values.loc[
            historical_dates < first_valid_raw_date
        ] = np.nan

    # Remove confirmed historical zero placeholders
    if measure in historical_zero_measures:

        zero_mask = values <= 0

        cleaning_summary[measure] = int(
            zero_mask.sum()
        )

        values.loc[zero_mask] = np.nan

    for date, value in zip(historical_dates, values):

        if pd.isna(value):
            continue

        historical_records.append({

            "date": date,
            "geography_level": "National",
            "geography_name": "Nigeria",
            "measure": measure,
            "index_value": value,
            "source_workbook": workbook.name,
            "source_sheet": "Table2 (2)",
            "index_base_year": 2024

        })


# ==================================================
# 8. RECENT DATA
# JANUARY 2023 - OCTOBER 2026
# ==================================================

recent_data = recent.iloc[3:49].copy()

recent_dates = parse_dates(
    recent_data,
    year_column=0,
    month_column=1
)

if recent_dates.isna().any():
    raise ValueError(
        f"Recent date parsing failed for "
        f"{recent_dates.isna().sum()} rows."
    )

if len(recent_data) != 46:
    raise ValueError(
        f"Expected 46 recent rows, "
        f"found {len(recent_data)}."
    )

if recent_dates.min() != pd.Timestamp("2023-01-01"):
    raise ValueError("Recent starting date is incorrect.")

if recent_dates.max() != pd.Timestamp("2026-10-01"):
    raise ValueError("Recent ending date is incorrect.")


# ==================================================
# 9. EXTRACT RECENT RECORDS
# ==================================================

recent_records = []

for column, measure in main_columns.items():

    values = pd.to_numeric(
        recent_data.iloc[:, column],
        errors="coerce"
    )

    for date, value in zip(recent_dates, values):

        if pd.isna(value):
            continue

        recent_records.append({

            "date": date,
            "geography_level": "National",
            "geography_name": "Nigeria",
            "measure": measure,
            "index_value": value,
            "source_workbook": workbook.name,
            "source_sheet": "Table2",
            "index_base_year": 2024

        })


# ==================================================
# 10. COMBINE DATASETS
# ==================================================

df = pd.DataFrame(
    historical_records + recent_records
)

df = df.sort_values(
    ["date", "measure"]
).reset_index(drop=True)


# ==================================================
# 11. DATA QUALITY CHECKS
# ==================================================

key_columns = [
    "date",
    "geography_level",
    "geography_name",
    "measure"
]

duplicates = df.duplicated(
    subset=key_columns
)

if duplicates.any():
    raise ValueError(
        f"Duplicate records detected: {duplicates.sum()}"
    )

df["index_value"] = pd.to_numeric(
    df["index_value"],
    errors="raise"
)

if not np.isfinite(df["index_value"]).all():
    raise ValueError(
        "Non-finite index values detected."
    )

if (df["index_value"] <= 0).any():
    raise ValueError(
        "Non-positive CPI values detected."
    )


# ==================================================
# 12. EXPORT DATASET
# ==================================================

df.to_csv(
    output_file,
    index=False
)


# ==================================================
# 13. EXTRACTION SUMMARY
# ==================================================

print("\n" + "=" * 75)
print("NATIONAL CPI EXTRACTION COMPLETE")
print("=" * 75)

print(f"Total records: {len(df):,}")

print(
    f"Unique measures: {df['measure'].nunique()}"
)

print(
    f"First observation: {df['date'].min():%B %Y}"
)

print(
    f"Last observation: {df['date'].max():%B %Y}"
)

print(
    f"Duplicate records: {df.duplicated(key_columns).sum()}"
)

print("\nHISTORICAL ZERO VALUES EXCLUDED")

for measure, count in cleaning_summary.items():
    print(f"{measure}: {count}")

print("\nRECORDS BY MEASURE")

print(
    df.groupby("measure")
    .agg(
        records=("index_value", "count"),
        first_date=("date", "min"),
        last_date=("date", "max")
    )
    .to_string()
)

print("\nRECORDS BY SOURCE")

print(
    df.groupby("source_sheet")
    .size()
    .to_string()
)

print(f"\nDataset saved to: {output_file}")

print("=" * 75)