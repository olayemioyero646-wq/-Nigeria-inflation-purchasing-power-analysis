from pathlib import Path
import pandas as pd


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

inflation_file = DATA / "cpi_inflation_rates.csv"
category_file = DATA / "category_inflation_october_2026.csv"
wage_file = DATA / "real_minimum_wage.csv"


# ============================================================
# LOAD DATASETS
# ============================================================

inflation = pd.read_csv(inflation_file, parse_dates=["date"])
categories = pd.read_csv(category_file)
wages = pd.read_csv(wage_file, parse_dates=["date"])

inflation = inflation.sort_values(["measure", "date"])
wages = wages.sort_values("date")


# ============================================================
# 1. HEADLINE, FOOD AND CORE INFLATION
# ============================================================

key_measures = ["All Items", "Food", "Core Index"]

key_data = inflation[
    inflation["measure"].isin(key_measures)
].copy()

key_data = key_data.dropna(subset=["yoy_inflation_pct"])

trend_results = []

for measure in key_measures:

    subset = key_data[key_data["measure"] == measure].copy()

    if subset.empty:
        continue

    latest = subset.iloc[-1]
    peak = subset.loc[subset["yoy_inflation_pct"].idxmax()]

    trend_results.append({
        "measure": measure,
        "first_available_date": subset["date"].min(),
        "latest_date": latest["date"],
        "latest_yoy_inflation_pct": latest["yoy_inflation_pct"],
        "historical_average_yoy_pct": subset["yoy_inflation_pct"].mean(),
        "peak_yoy_inflation_pct": peak["yoy_inflation_pct"],
        "peak_date": peak["date"]
    })

trend_summary = pd.DataFrame(trend_results)

trend_summary.to_csv(
    DATA / "final_inflation_summary.csv",
    index=False
)


# ============================================================
# 2. FOOD INFLATION VS HEADLINE INFLATION
# ============================================================

comparison = key_data[
    key_data["measure"].isin(["All Items", "Food"])
].pivot(
    index="date",
    columns="measure",
    values="yoy_inflation_pct"
).dropna()

comparison["food_minus_headline_pct_points"] = (
    comparison["Food"] - comparison["All Items"]
)

comparison_months = len(comparison)

food_higher_months = (
    comparison["food_minus_headline_pct_points"] > 0
).sum()

largest_gap_date = (
    comparison["food_minus_headline_pct_points"].idxmax()
)

largest_gap = (
    comparison.loc[
        largest_gap_date,
        "food_minus_headline_pct_points"
    ]
)

food_summary = pd.DataFrame([{
    "comparable_months": comparison_months,
    "months_food_inflation_higher": food_higher_months,
    "percentage_of_months_food_higher": (
        food_higher_months / comparison_months * 100
        if comparison_months else None
    ),
    "average_food_headline_gap_pp": (
        comparison["food_minus_headline_pct_points"].mean()
    ),
    "largest_food_headline_gap_pp": largest_gap,
    "largest_gap_date": largest_gap_date
}])

comparison.to_csv(
    DATA / "food_vs_headline_inflation.csv"
)

food_summary.to_csv(
    DATA / "food_vs_headline_summary.csv",
    index=False
)


# ============================================================
# 3. EXPENDITURE CATEGORY RANKING
# ============================================================

categories = categories.dropna(
    subset=["yoy_inflation_pct"]
).sort_values(
    "yoy_inflation_pct",
    ascending=False
).reset_index(drop=True)

categories.insert(
    0,
    "inflation_rank",
    range(1, len(categories) + 1)
)

categories.to_csv(
    DATA / "final_category_inflation_ranking.csv",
    index=False
)


# ============================================================
# 4. REAL MINIMUM WAGE ANALYSIS
# ============================================================

wages = wages.dropna(
    subset=["real_minimum_wage", "monthly_minimum_wage"]
).sort_values("date")

first_wage = wages.iloc[0]
latest_wage = wages.iloc[-1]

real_wage_change = (
    (
        latest_wage["real_minimum_wage"]
        / first_wage["real_minimum_wage"]
    ) - 1
) * 100

wage_summary = pd.DataFrame([{
    "baseline_date": first_wage["date"],
    "latest_date": latest_wage["date"],
    "baseline_nominal_wage": first_wage["monthly_minimum_wage"],
    "latest_nominal_wage": latest_wage["monthly_minimum_wage"],
    "baseline_real_wage": first_wage["real_minimum_wage"],
    "latest_real_wage": latest_wage["real_minimum_wage"],
    "real_wage_change_pct": real_wage_change,
    "latest_purchasing_power_index": (
        latest_wage["purchasing_power_index"]
    ),
    "latest_purchasing_power_change_pct": (
        latest_wage["purchasing_power_change_pct"]
    )
}])

wage_summary.to_csv(
    DATA / "final_minimum_wage_summary.csv",
    index=False
)


# ============================================================
# 5. GENERATE FINAL ANALYSIS REPORT
# ============================================================

report = []

report.append("=" * 75)
report.append("NIGERIA: INFLATION AND CHANGING PURCHASING POWER")
report.append("FINAL ANALYTICAL SUMMARY")
report.append("=" * 75)

report.append("\n1. HEADLINE, FOOD AND CORE INFLATION")

for _, row in trend_summary.iterrows():

    report.append(
        f"\n{row['measure']}:"
        f"\n  Latest observation: {row['latest_date']:%B %Y}"
        f"\n  Latest YoY inflation: "
        f"{row['latest_yoy_inflation_pct']:.2f}%"
        f"\n  Historical average YoY inflation: "
        f"{row['historical_average_yoy_pct']:.2f}%"
        f"\n  Highest observed YoY inflation: "
        f"{row['peak_yoy_inflation_pct']:.2f}%"
        f"\n  Peak date: {row['peak_date']:%B %Y}"
    )

report.append("\n\n2. FOOD VS HEADLINE INFLATION")

food_row = food_summary.iloc[0]

report.append(
    f"\nComparable months: {food_row['comparable_months']}"
    f"\nMonths food inflation exceeded headline: "
    f"{food_row['months_food_inflation_higher']}"
    f"\nPercentage of comparable months: "
    f"{food_row['percentage_of_months_food_higher']:.2f}%"
    f"\nAverage food-headline gap: "
    f"{food_row['average_food_headline_gap_pp']:.2f} percentage points"
    f"\nLargest gap: "
    f"{food_row['largest_food_headline_gap_pp']:.2f} percentage points"
    f"\nDate of largest gap: "
    f"{food_row['largest_gap_date']:%B %Y}"
)

report.append("\n\n3. OCTOBER 2026 EXPENDITURE CATEGORY RANKING")

for _, row in categories.iterrows():

    report.append(
        f"\n{int(row['inflation_rank'])}. "
        f"{row['measure']}: "
        f"{row['yoy_inflation_pct']:.2f}%"
    )

report.append("\n\n4. REAL MINIMUM WAGE")

report.append(
    f"\nBaseline date: {first_wage['date']:%B %Y}"
    f"\nLatest date: {latest_wage['date']:%B %Y}"
    f"\nBaseline nominal wage: "
    f"NGN {first_wage['monthly_minimum_wage']:,.2f}"
    f"\nLatest nominal wage: "
    f"NGN {latest_wage['monthly_minimum_wage']:,.2f}"
    f"\nBaseline real wage: "
    f"NGN {first_wage['real_minimum_wage']:,.2f}"
    f"\nLatest real wage: "
    f"NGN {latest_wage['real_minimum_wage']:,.2f}"
    f"\nChange in real wage: {real_wage_change:.2f}%"
    f"\nLatest purchasing power index: "
    f"{latest_wage['purchasing_power_index']:.2f}"
    f"\nPurchasing power change: "
    f"{latest_wage['purchasing_power_change_pct']:.2f}%"
)

report.append("\n\n5. METHODOLOGICAL LIMITATIONS")

report.append(
    "\n- CPI measures changes in consumer prices, not individual household expenditure."
    "\n- Category inflation rates are not weighted contributions to headline inflation."
    "\n- Real minimum wage is a CPI-adjusted statutory wage proxy."
    "\n- Statutory wage rates do not establish the actual wages received by every worker."
    "\n- The analysis does not directly measure household poverty or affordability."
    "\n- Historical averages reflect the available observations for each measure."
)

report.append("\n" + "=" * 75)
report.append("END OF ANALYTICAL SUMMARY")
report.append("=" * 75)

report_path = REPORTS / "final_analysis_summary.txt"

report_path.write_text(
    "\n".join(report),
    encoding="utf-8"
)


# ============================================================
# COMPLETION
# ============================================================

print("\nFINAL ANALYSIS COMPLETED")
print("=" * 60)

print("\nGenerated files:")
print("1. data/processed/final_inflation_summary.csv")
print("2. data/processed/food_vs_headline_inflation.csv")
print("3. data/processed/food_vs_headline_summary.csv")
print("4. data/processed/final_category_inflation_ranking.csv")
print("5. data/processed/final_minimum_wage_summary.csv")
print("6. reports/final_analysis_summary.txt")

print("\nFinal report saved successfully.")