import pandas as pd
from pathlib import Path

workbook = Path("data/raw/nbs_cpi/2026/cpi_1New_October2026.xlsx")

sheets = ["Table2", "Table2 (2)"]

for sheet in sheets:
    df = pd.read_excel(workbook, sheet_name=sheet, header=None)

    print("\n" + "=" * 80)
    print(f"WORKSHEET: {sheet}")
    print("=" * 80)

    if sheet == "Table2":
        start_row = 3
        end_row = 49
        measure_columns = range(2, 27)
    else:
        start_row = 3
        end_row = 364
        measure_columns = range(2, 41)

    observations = df.iloc[start_row:end_row].copy()

    years = observations.iloc[:, 0].ffill()

    for col in measure_columns:
        name = df.iloc[1, col]

        if pd.isna(name):
            continue

        values = pd.to_numeric(
            observations.iloc[:, col],
            errors="coerce"
        )

        valid = values.dropna()

        if valid.empty:
            first = "None"
            last = "None"
        else:
            first_idx = valid.index[0]
            last_idx = valid.index[-1]

            first = (
                f"{observations.loc[first_idx, 1]} "
                f"{int(years.loc[first_idx])}"
            )

            last = (
                f"{observations.loc[last_idx, 1]} "
                f"{int(years.loc[last_idx])}"
            )

        print(
            f"Column {col:2} | "
            f"{str(name).replace(chr(10), ' ')[:48]:48} | "
            f"Available: {len(valid):3} | "
            f"First month: {first} | "
            f"Last month: {last}"
        )