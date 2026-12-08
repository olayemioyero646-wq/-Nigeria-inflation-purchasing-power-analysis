# Data Dictionary

## 1. Overview

This document describes the structure, fields, data types, units and meanings of the datasets used in the **Inflation and the Erosion of Purchasing Power in Nigeria (1995–2026)** project.

The project uses Consumer Price Index (CPI) data published by the National Bureau of Statistics (NBS) and statutory national minimum wage information.

The primary processed dataset is:

`data/processed/national_cpi_long.csv`

It contains consolidated Nigerian CPI observations from January 1995 to October 2026.

## 2. National CPI Dataset

**File:** `national_cpi_long.csv`  
**Records:** 6,249  
**Columns:** 8  
**CPI reference base:** 2024 = 100

| Column | Data type | Description |
|---|---|---|
| `date` | DATE | Month to which the CPI observation applies. |
| `geography_level` | VARCHAR | Geographic classification of the observation. |
| `geography_name` | VARCHAR | Name of the geographic area represented. |
| `measure` | VARCHAR | CPI measure or expenditure category. |
| `index_value` | DECIMAL | Recorded CPI index value. |
| `source_workbook` | VARCHAR | Name of the original Excel workbook. |
| `source_sheet` | VARCHAR | Worksheet from which the observation was extracted. |
| `index_base_year` | INTEGER | Reference base year of the CPI index. |

### Key Information

- Each record represents a CPI observation for a particular date, geographic area and measure.
- The expected composite key is `date + geography_level + geography_name + measure`.
- The dataset is stored in long format.
- Missing historical observations are not artificially estimated or filled.
- The analytical focus of this project is national-level CPI data.

## 3. CPI Inflation Rates Dataset

**File:** `cpi_inflation_rates.csv`

This dataset contains processed CPI observations alongside calculated month-on-month and year-on-year inflation rates.

| Column | Data type | Description |
|---|---|---|
| `date` | DATE | Month of the CPI observation. |
| `geography_level` | VARCHAR | Geographic classification. |
| `geography_name` | VARCHAR | Geographic area represented. |
| `measure` | VARCHAR | CPI measure or expenditure category. |
| `index_value` | DECIMAL | CPI index value. |
| `source_workbook` | VARCHAR | Original source workbook. |
| `source_sheet` | VARCHAR | Original source worksheet. |
| `index_base_year` | INTEGER | CPI reference base year. |
| `mom_inflation_pct` | DECIMAL | Calculated month-on-month inflation rate (%). |
| `yoy_inflation_pct` | DECIMAL | Calculated year-on-year inflation rate (%). |

### Derived Measures

**Month-on-month inflation**

Percentage change in the CPI compared with the preceding month.

**Year-on-year inflation**

Percentage change in the CPI compared with the same month in the previous year.

Inflation rates are expressed as percentages.

## 4. National Minimum Wage Dataset

**File:** `national_minimum_wage.csv`

This dataset contains the statutory monthly national minimum wage rates used in the real minimum wage analysis.

| Column | Data type | Description |
|---|---|---|
| `effective_month` | DATE | Calendar month assigned to the corresponding statutory wage rate in the monthly analysis. |
| `monthly_minimum_wage` | INTEGER | Statutory monthly minimum wage in Nigerian naira (₦). |

### Dataset Observations

| Assigned month | Monthly minimum wage |
|---|---:|
| March 2011 | ₦18,000 |
| April 2019 | ₦30,000 |
| July 2024 | ₦70,000 |

### Important Methodological Note

The dates in this dataset represent monthly assignment periods, not the exact legal commencement dates.

The corresponding statutory commencement dates are:

- 15 March 2011 — ₦18,000.
- 18 April 2019 — ₦30,000.
- 29 July 2024 — ₦70,000.

For the monthly analysis, each revised wage is assigned to its respective calendar month. Wage changes are not prorated within the month.

These values represent statutory rates, not verified individual earnings.

## 5. Real Minimum Wage Dataset

**File:** `real_minimum_wage.csv`

This dataset contains the CPI-adjusted statutory minimum wage analysis.

| Column | Data type | Description |
|---|---|---|
| `date` | DATE | Monthly observation date. |
| `effective_month` | DATE | Calendar month assigned to the applicable statutory wage rate. |
| `monthly_minimum_wage` | INTEGER | Applicable nominal monthly minimum wage in naira. |
| `index_value` | DECIMAL | National All Items CPI index value for the observation month. |
| `real_minimum_wage` | DECIMAL | CPI-adjusted minimum wage expressed in March 2011 naira. |
| `purchasing_power_index` | DECIMAL | Purchasing power relative to the March 2011 baseline, indexed to 100. |
| `purchasing_power_change_pct` | DECIMAL | Percentage change in purchasing power relative to the March 2011 baseline. |

### Calculation Method

The real minimum wage is calculated using:

Real Minimum Wage = Nominal Minimum Wage × (Baseline CPI / Current CPI)

The purchasing power index is calculated as:

Purchasing Power Index = (Current Real Wage / Baseline Real Wage) × 100

The baseline is March 2011, when the statutory monthly minimum wage was ₦18,000.

Real wage values are expressed in March 2011 naira.

The results estimate changes in the purchasing power represented by the statutory minimum wage. They do not establish the actual earnings or purchasing power of every Nigerian worker.

## 6. Final Minimum Wage Summary

**File:** `final_minimum_wage_summary.csv`

This dataset summarises the change in nominal and inflation-adjusted statutory minimum wage between the March 2011 baseline and the latest available observation.

| Column | Data type | Description |
|---|---|---|
| `baseline_date` | DATE | Date of the baseline minimum wage observation. |
| `latest_date` | DATE | Date of the latest minimum wage observation. |
| `baseline_nominal_wage` | DECIMAL | Nominal statutory monthly minimum wage at the baseline date (₦). |
| `latest_nominal_wage` | DECIMAL | Nominal statutory monthly minimum wage at the latest date (₦). |
| `baseline_real_wage` | DECIMAL | Inflation-adjusted minimum wage at the baseline date, expressed in March 2011 naira (₦). |
| `latest_real_wage` | DECIMAL | Inflation-adjusted minimum wage at the latest date, expressed in March 2011 naira (₦). |
| `real_wage_change_pct` | DECIMAL | Percentage change in real minimum wage between the baseline and latest dates. |
| `latest_purchasing_power_index` | DECIMAL | Purchasing power index at the latest date, with March 2011 = 100. |
| `latest_purchasing_power_change_pct` | DECIMAL | Percentage change in purchasing power between the baseline and latest dates. |

The latest observation is October 2026. The summary compares the nominal statutory wage with its CPI-adjusted value to estimate the change in purchasing power since March 2011.

## 7. Category Inflation Datasets

This section documents the datasets used to examine differences in year-on-year inflation across expenditure categories.

### 7.1 October 2026 Category Inflation

**File:** `category_inflation_october_2026.csv`

Contains the October 2026 year-on-year inflation rate for each available expenditure category.

| Column | Data type | Description |
|---|---|---|
| `measure` | VARCHAR | Name of the CPI expenditure category. |
| `yoy_inflation_pct` | DECIMAL | October 2026 year-on-year inflation rate (%). |

### 7.2 Final Category Inflation Ranking

**File:** `final_category_inflation_ranking.csv`

Contains expenditure categories ranked by their October 2026 year-on-year inflation rates, from highest to lowest.

| Column | Data type | Description |
|---|---|---|
| `inflation_rank` | INTEGER | Position of the category in descending inflation order. |
| `measure` | VARCHAR | Name of the CPI expenditure category. |
| `yoy_inflation_pct` | DECIMAL | October 2026 year-on-year inflation rate (%). |

### Interpretation Note

The category inflation rates measure price changes within individual expenditure categories.

They are not weighted contributions to headline inflation and should not be interpreted as showing how much each category contributed to the overall CPI increase.

## 8. Final Inflation Summary

**File:** `final_inflation_summary.csv`

This dataset summarises the historical year-on-year inflation performance of the All Items, Food and Core Index measures.

| Column | Data type | Description |
|---|---|---|
| `measure` | VARCHAR | CPI measure being summarised. |
| `first_available_date` | DATE | First date with an available year-on-year inflation observation. |
| `latest_date` | DATE | Latest date with an available year-on-year inflation observation. |
| `latest_yoy_inflation_pct` | DECIMAL | Latest available year-on-year inflation rate (%). |
| `historical_average_yoy_pct` | DECIMAL | Arithmetic mean of available monthly year-on-year inflation observations (%). |
| `peak_yoy_inflation_pct` | DECIMAL | Highest observed year-on-year inflation rate within the available dataset (%). |
| `peak_date` | DATE | Date on which the highest observed rate occurred. |

### Interpretation Note

Historical averages are arithmetic means of available monthly observations. They are not weighted averages.

Peak values refer to the highest observations within the available dataset and should not automatically be interpreted as all-time historical records.

## 9. Food Versus Headline Inflation Datasets

These datasets support the comparison between food inflation and headline inflation.

### 9.1 Monthly Food and Headline Inflation Comparison

**File:** `food_vs_headline_inflation.csv`

Contains monthly year-on-year inflation observations for All Items and Food, alongside the difference between the two rates.

| Column | Data type | Description |
|---|---|---|
| `date` | DATE | Month of the inflation observation. |
| `All Items` | DECIMAL | Headline year-on-year inflation rate (%). |
| `Food` | DECIMAL | Food year-on-year inflation rate (%). |
| `food_minus_headline_pct_points` | DECIMAL | Difference between Food and All Items inflation rates, expressed in percentage points. |

A positive difference indicates that food inflation exceeded headline inflation in that month. A negative difference indicates that headline inflation was higher.

### 9.2 Food Versus Headline Inflation Summary

**File:** `food_vs_headline_summary.csv`

Summarises the comparison across months for which both Food and All Items year-on-year inflation observations are available.

| Column | Data type | Description |
|---|---|---|
| `comparable_months` | INTEGER | Number of months with available observations for both measures. |
| `months_food_inflation_higher` | INTEGER | Number of comparable months in which food inflation exceeded headline inflation. |
| `percentage_of_months_food_higher` | DECIMAL | Percentage of comparable months in which food inflation was higher. |
| `average_food_headline_gap_pp` | DECIMAL | Average difference between food and headline inflation, in percentage points. |
| `largest_food_headline_gap_pp` | DECIMAL | Largest observed positive difference between food and headline inflation, in percentage points. |
| `largest_gap_date` | DATE | Date on which the largest positive difference occurred. |

## 10. Key Inflation Trends

**File:** `key_inflation_trends.csv`

Contains the monthly year-on-year inflation trends for the three principal measures used in the project: All Items, Core Index and Food.

| Column | Data type | Description |
|---|---|---|
| `date` | DATE | Month of the inflation observation. |
| `All Items` | DECIMAL | Headline year-on-year inflation rate (%). |
| `Core Index` | DECIMAL | Core year-on-year inflation rate (%). |
| `Food` | DECIMAL | Food year-on-year inflation rate (%). |

This dataset supports the comparison and visualisation of headline, core and food inflation trends over time.

## 11. Data Quality Considerations

The processed datasets were subjected to validation and coverage checks.

### Validation Checks

- Duplicate observations were checked using the expected composite key.
- Missing values and invalid CPI observations were examined.
- Non-finite and non-positive CPI index values were checked.
- Historical coverage was assessed across CPI measures.
- Overlapping observations from different NBS workbook formats were compared.

### Historical Coverage

Not all CPI measures have the same historical coverage.

- Some measures have shorter historical series than others.
- Imported Food has valid coverage beginning in November 2009.
- Zero placeholders in Education Services, Information and Communication, and Restaurants and Accommodation Services from January 1995 to September 2001 were treated as unavailable observations.
- Missing historical observations were not imputed or artificially filled.

### Coverage Report

**File:** `cpi_coverage_report.csv`

Summarises the available observation coverage for each CPI measure.

| Column | Data type | Description |
|---|---|---|
| `measure` | VARCHAR | CPI measure or expenditure category. |
| `observations` | INTEGER | Number of available observations. |
| `first_date` | DATE | Date of the first available observation. |
| `last_date` | DATE | Date of the last available observation. |

## 12. Units of Measurement

| Variable | Unit |
|---|---|
| CPI index | Index points |
| Month-on-month inflation | Percentage (%) |
| Year-on-year inflation | Percentage (%) |
| Nominal minimum wage | Nigerian naira (₦) |
| Real minimum wage | March 2011 naira (₦) |
| Purchasing power index | Index, March 2011 = 100 |
| Purchasing power change | Percentage (%) |
| Food-headline inflation difference | Percentage points |
| Historical average inflation | Percentage (%) |
| Category inflation ranking | Rank position |

### Important Distinction

Percentage (%) and percentage points are different units.

Inflation rates are expressed as percentages, while the difference between two inflation rates is expressed in percentage points.

## 13. Data Storage and Project Structure

The project separates raw source files, processed datasets, analysis scripts, reports and visual outputs.

```text
retail-business-analysis/
│
├── data/
│   ├── raw/
│   │   └── nbs_cpi/
│   │
│   └── processed/
│       ├── national_cpi_long.csv
│       ├── cpi_inflation_rates.csv
│       ├── national_minimum_wage.csv
│       ├── real_minimum_wage.csv
│       ├── final_minimum_wage_summary.csv
│       ├── category_inflation_october_2026.csv
│       ├── final_category_inflation_ranking.csv
│       ├── final_inflation_summary.csv
│       ├── food_vs_headline_inflation.csv
│       ├── food_vs_headline_summary.csv
│       ├── key_inflation_trends.csv
│       └── cpi_coverage_report.csv
│
├── reports/
│   ├── final_project_report.md
│   └── final_analysis_summary.txt
│
├── src/
│   ├── validation/
│   └── exploration/
│
├── visuals/
│
├── DATA_DICTIONARY.md
├── METHODOLOGY.md
├── PROJECT_LOG.md
├── README.md
└── .gitignore
```

Raw NBS workbooks are excluded from version control because of their size and source-file management requirements. Processed analytical datasets are retained in the repository.

Users seeking to reproduce the extraction process must obtain the original source workbooks from the NBS data catalogue.

## 14. Project Information

**Project:** Retail Business Analysis  
**Project Focus:** Inflation and the Erosion of Purchasing Power in Nigeria (1995–2026)  
**Primary Data Source:** National Bureau of Statistics (NBS)  
**Geographic Focus:** Nigeria  
**CPI Study Period:** January 1995 – October 2026  
**Real Minimum Wage Analysis Period:** March 2011 – October 2026  
**Primary Tools:** Python, Pandas, Matplotlib and Git

**Source Catalogue:**  
https://microdata.nigerianstat.gov.ng/index.php/catalog/154