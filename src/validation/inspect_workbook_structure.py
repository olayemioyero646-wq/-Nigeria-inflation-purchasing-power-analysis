import pandas as pd
from pathlib import Path

# Path to the October 2026 NBS CPI workbook
workbook = Path("data/raw/nbs_cpi/2026/cpi_1New_October2026.xlsx")

# Verify that the workbook exists
if not workbook.exists():
    raise FileNotFoundError(f"Workbook not found: {workbook}")

# Load the Excel workbook
excel_file = pd.ExcelFile(workbook)

print("=" * 90)
print("NBS CPI WORKBOOK STRUCTURAL INSPECTION")
print(f"Workbook: {workbook.name}")
print(f"Worksheets: {len(excel_file.sheet_names)}")
print("=" * 90)

# Inspect each worksheet
for sheet in excel_file.sheet_names:

    df = pd.read_excel(
        workbook,
        sheet_name=sheet,
        header=None
    )

    print("\n" + "=" * 90)
    print(f"WORKSHEET: {sheet}")
    print(f"Dimensions: {df.shape[0]} rows × {df.shape[1]} columns")
    print("=" * 90)

    # 1. Display the first eight rows across all columns
    print("\n1. TOP ROWS — COLUMN STRUCTURE")
    print(df.head(8).to_string(index=True, header=False))

    # 2. Identify non-empty values in the first two columns
    print("\n2. NON-EMPTY VALUES IN FIRST TWO COLUMNS")
    print(
        df.loc[
            df.iloc[:, 0].notna(),
            df.columns[:2]
        ].to_string(index=True, header=False)
    )

    # 3. Display the final eight rows
    print("\n3. FINAL EIGHT ROWS")
    print(
        df.tail(8).iloc[:, :min(5, df.shape[1])]
        .to_string(index=True, header=False)
    )

    # 4. Report missing values per column
    print("\n4. MISSING VALUES PER COLUMN")
    print(df.isna().sum().to_string())

    # 5. Special inspection for Table-5
    if sheet == "Table-5":
        print("\n5. COMPLETE TABLE-5 HEADER AND FIRST OBSERVATIONS")
        print(
            df.iloc[6:16, :]
            .to_string(index=True, header=False)
        )

print("\n" + "=" * 90)
print("INSPECTION COMPLETED")
print("=" * 90)