import pandas as pd
from pathlib import Path

workbook = Path("data/raw/nbs_cpi/2024/cpi_1NewNov_2024.xlsx")

excel_file = pd.ExcelFile(workbook)

for sheet in excel_file.sheet_names:
    df = pd.read_excel(workbook, sheet_name=sheet, header=None)

    print(f"\n{'=' * 70}")
    print(f"WORKSHEET: {sheet}")
    print(f"Dimensions: {df.shape}")
    print("=" * 70)

    if sheet == "Table1":
        print("FIRST 10 ROWS:")
        print(df.iloc[:10, :5].to_string(index=True, header=False))

        print("\nLAST 15 ROWS:")
        print(df.iloc[-15:, :5].to_string(index=True, header=False))