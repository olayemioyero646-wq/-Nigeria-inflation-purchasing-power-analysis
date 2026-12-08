import pandas as pd
import numpy as np

workbook = "data/raw/nbs_cpi/2026/cpi_1New_October2026.xlsx"

# Load the two worksheets
main = pd.read_excel(workbook, sheet_name="Table2", header=None)
historical = pd.read_excel(workbook, sheet_name="Table2 (2)", header=None)

# Corresponding columns in each worksheet
main_columns = list(range(2, 11)) + list(range(14, 27))

historical_columns = [
    3, 5, 7, 9, 11, 12, 13, 14, 15, 17, 19,
    21, 23, 25, 27, 29, 31, 33, 35, 37, 38, 40
]

# February–December 2024
main_values = main.iloc[16:27, main_columns].apply(
    pd.to_numeric, errors="coerce"
)

historical_values = historical.iloc[352:363, historical_columns].apply(
    pd.to_numeric, errors="coerce"
)

print("\n2024 OVERLAP VALIDATION")
print("Main Table2 compared with Historical Table2 (2)")
print("=" * 65)

for position, (main_col, historical_col) in enumerate(
    zip(main_columns, historical_columns)
):
    differences = (
        main_values.iloc[:, position].to_numpy()
        - historical_values.iloc[:, position].to_numpy()
    )

    valid = np.isfinite(differences)

    if valid.any():
        matches = np.isclose(
            differences[valid], 0, atol=1e-8, rtol=1e-8
        ).sum()

        maximum_difference = np.abs(differences[valid]).max()
    else:
        matches = 0
        maximum_difference = np.nan

    measure = str(main.iloc[1, main_col])

    print(
        f"{measure[:40]:40} "
        f"{matches:2}/11 matches   "
        f"Maximum difference: {maximum_difference:.8f}"
    )
    print("\n\nMAIN TABLE2 HEADERS")
for i, value in enumerate(main.iloc[1]):
    if pd.notna(value):
        print(i, repr(value))

print("\n\nHISTORICAL TABLE2 (2) HEADERS")
for i, value in enumerate(historical.iloc[1]):
    if pd.notna(value):
        print(i, repr(value))
print("\nMAIN TABLE2: 2024 VALUES")
print(main.iloc[16:27, [7, 8, 9, 10, 25]].to_string())

print("\nHISTORICAL TABLE2 (2): 2024 VALUES")
print(historical.iloc[352:363, [12, 13, 14, 15, 38]].to_string())       
print("\nMAIN TABLE2: ROWS 12–30")
print(main.iloc[12:31, :16].to_string())

print("\nHISTORICAL TABLE2 (2): ROWS 348–367")
print(historical.iloc[348:368, :16].to_string())