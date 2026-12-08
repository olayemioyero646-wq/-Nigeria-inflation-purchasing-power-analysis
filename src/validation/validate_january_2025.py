import pandas as pd
import numpy as np
from pathlib import Path

workbook = Path("data/raw/nbs_cpi/2026/cpi_1New_October2026.xlsx")

main = pd.read_excel(workbook, sheet_name="Table2", header=None)
historical = pd.read_excel(workbook, sheet_name="Table2 (2)", header=None)

main_columns = list(range(2, 11)) + list(range(14, 27))

historical_columns = [
    3, 5, 7, 9, 11, 12, 13, 14, 15, 17, 19,
    21, 23, 25, 27, 29, 31, 33, 35, 37, 38, 40
]

print("JANUARY 2025 BRIDGE VALIDATION")
print("=" * 85)

for mc, hc in zip(main_columns, historical_columns):
    name = str(main.iloc[1, mc])

    a = pd.to_numeric(main.iloc[27, mc], errors="coerce")
    b = pd.to_numeric(historical.iloc[363, hc], errors="coerce")

    if pd.isna(a) and pd.isna(b):
        print(f"{name[:50]:50} | NOT AVAILABLE")
    elif pd.isna(a) or pd.isna(b):
        print(f"{name[:50]:50} | INCONSISTENT COVERAGE")
    else:
        match = np.isclose(a, b, rtol=1e-8, atol=1e-8)
        print(f"{name[:50]:50} | {'PASS' if match else 'MISMATCH'}")

print("=" * 85)