import pandas as pd
import numpy as np
from pathlib import Path

workbook = Path(
    "data/raw/nbs_cpi/2026/cpi_1New_October2026.xlsx"
)

main = pd.read_excel(
    workbook,
    sheet_name="Table2",
    header=None
)

historical = pd.read_excel(
    workbook,
    sheet_name="Table2 (2)",
    header=None
)

# January 2023 to December 2024: 24 months
main_data = main.iloc[3:27]
historical_data = historical.iloc[339:363]

# Corresponding columns in both worksheets
main_columns = list(range(2, 11)) + list(range(14, 27))

historical_columns = [
    3, 5, 7, 9, 11, 12, 13, 14, 15, 17, 19,
    21, 23, 25, 27, 29, 31, 33, 35, 37, 38, 40
]

print("=" * 90)
print("EXTENDED CPI OVERLAP VALIDATION")
print("Period: January 2023 – December 2024")
print("=" * 90)

for main_col, historical_col in zip(
    main_columns,
    historical_columns
):
    measure = main.iloc[1, main_col]

    main_values = pd.to_numeric(
        main_data.iloc[:, main_col],
        errors="coerce"
    ).to_numpy(dtype=float)

    historical_values = pd.to_numeric(
        historical_data.iloc[:, historical_col],
        errors="coerce"
    ).to_numpy(dtype=float)

    main_valid = np.isfinite(main_values)
    historical_valid = np.isfinite(historical_values)

    if not main_valid.any() and not historical_valid.any():
        print(f"{str(measure)[:48]:48} | NOT AVAILABLE IN BOTH")
        continue

    if not np.array_equal(main_valid, historical_valid):
        print(
            f"{str(measure)[:48]:48} | "
            f"INCONSISTENT COVERAGE | "
            f"Main: {main_valid.sum()} | "
            f"Historical: {historical_valid.sum()}"
        )
        continue

    if main_valid.sum() == 0:
        continue

    differences = np.abs(
        main_values[main_valid] -
        historical_values[historical_valid]
    )

    matches = np.isclose(
        main_values[main_valid],
        historical_values[historical_valid],
        rtol=1e-8,
        atol=1e-8
    )

    status = "PASS" if matches.all() else "MISMATCH"

    print(
        f"{str(measure)[:48]:48} | "
        f"{matches.sum():2}/24 matches | "
        f"Max difference: {differences.max():.10f} | "
        f"{status}"
    )

print("=" * 90)
print("VALIDATION COMPLETE")
print("=" * 90)