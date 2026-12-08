import pandas as pd
from pathlib import Path

file_path = Path(
    "data/raw/nbs_cpi/2026/cpi_1New_October2026.xlsx"
)

df = pd.read_excel(
    file_path,
    sheet_name="Table2 (2)",
    header=None
)

years = pd.to_numeric(df.iloc[3:339, 0], errors="coerce").ffill()

months = (
    df.iloc[3:339, 1]
    .astype("string")
    .str.strip()
    .str[:3]
)

month_numbers = pd.to_datetime(
    months, format="%b", errors="coerce"
).dt.month

dates = pd.to_datetime({
    "year": years,
    "month": month_numbers,
    "day": 1
})

categories = {
    "Education Services": (34, 35),
    "Information and Communication": (30, 31),
    "Restaurants and Accommodation Services": (36, 37)
}

for name, (raw_col, revised_col) in categories.items():
    raw = pd.to_numeric(
        df.iloc[3:339, raw_col], errors="coerce"
    ).reset_index(drop=True)

    revised = pd.to_numeric(
        df.iloc[3:339, revised_col], errors="coerce"
    ).reset_index(drop=True)

    result = pd.DataFrame({
        "date": dates.reset_index(drop=True),
        "raw_value": raw,
        "revised_value": revised
    })

    print("\n" + "=" * 65)
    print(name)
    print("=" * 65)

    print("First non-zero raw observation:")
    print(result.loc[result["raw_value"] > 0].head(1).to_string(index=False))

    print("\nFirst non-zero revised observation:")
    print(result.loc[result["revised_value"] > 0].head(1).to_string(index=False))

    print("\nZero counts:")
    print("Raw:", (result["raw_value"] == 0).sum())
    print("Revised:", (result["revised_value"] == 0).sum())