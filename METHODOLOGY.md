# Methodology

## 1. Project Overview

This project analyses changes in Nigeria's Consumer Price Index (CPI), examines historical inflation patterns and assesses changes in the purchasing power represented by the statutory national minimum wage.

The study covers January 1995 to October 2026 and uses CPI data published by the National Bureau of Statistics (NBS).

The analysis focuses on:

- Historical headline, food and core inflation trends.
- Differences between food and headline inflation.
- Inflation patterns across 13 expenditure categories.
- Changes in the inflation-adjusted value of the statutory national minimum wage.

## 2. Data Source

**Primary source:** National Bureau of Statistics (NBS)

**NBS Microdata Catalog:**

https://microdata.nigerianstat.gov.ng/index.php/catalog/154

The consolidated October 2026 workbook contains historical and recent CPI observations.

The CPI series uses the 2024 reference base (2024 = 100), with a 2023 weight reference period.

The CPI classification follows 13 expenditure divisions based on COICOP 2018.

## 3. Data Collection and Extraction

The original NBS Excel workbooks were inspected to identify relevant worksheets, historical observations and recent CPI measures.

The extraction process used:

- `Table2 (2)` for the historical CPI series.
- `Table2` for recent CPI observations.

The extracted records were consolidated into:

`data/processed/national_cpi_long.csv`

The processed dataset contains eight fields:

- Date
- Geography level
- Geography name
- Measure
- Index value
- Source workbook
- Source worksheet
- Index base year

The final dataset contains 6,249 records across 25 CPI measures, covering January 1995 to October 2026.

The dataset is stored in long format, with each record representing a CPI observation for a particular date, geographic area and measure.

## 4. Historical Data Validation

Historical and recent CPI observations were compared across overlapping periods to assess consistency between the source worksheets.

Validation results included:

- 17 measures matched across all 11 comparable months from February to December 2024.
- 17 measures matched across 24 comparable months from January 2023 to December 2024.
- 22 measures passed the January 2025 bridge validation.
- Five measures were unavailable in both worksheets for the earlier overlap comparison.

These checks helped identify inconsistencies and establish the continuity of comparable historical and recent CPI observations before consolidation.

Validation scripts are stored in:

`src/validation/`

## 5. Missing Values and Data Quality

Missing observations were not estimated or replaced with artificial values.

Three historical expenditure categories contained zero placeholders from January 1995 to September 2001:

- Education Services
- Information and Communication
- Restaurants and Accommodation Services

These 243 zero placeholders were treated as unavailable observations rather than valid CPI index values. Their usable historical coverage begins in October 2001.

The Imported Food series was restricted to its verified original coverage beginning in November 2009.

The processed dataset was checked for:

- Duplicate records.
- Missing values within stored observations.
- Non-finite values.
- Non-positive CPI index values.
- Unexpected values requiring investigation.
- Coverage inconsistencies.

A CPI coverage report was generated to document the available observation periods for each measure.

The report is available at:

`data/processed/cpi_coverage_report.csv`

## 6. Inflation Rate Calculations

Inflation rates were calculated from CPI index values.

### Month-on-Month Inflation

Month-on-month inflation measures the percentage change in the CPI relative to the preceding month.

Formula:

MoM = ((CPI_t / CPI_t-1) - 1) × 100

### Year-on-Year Inflation

Year-on-year inflation measures the percentage change in the CPI relative to the same month in the previous year.

Formula:

YoY = ((CPI_t / CPI_t-12) - 1) × 100

Calculations were performed only where the required comparison observations were available.

The resulting dataset is:

`data/processed/cpi_inflation_rates.csv`

Inflation rates are expressed as percentages.

## 7. Historical Inflation Analysis

The analysis examined three principal CPI measures:

- All Items (headline inflation).
- Food inflation.
- Core inflation.

Historical averages were calculated as arithmetic means of the available monthly year-on-year inflation observations for each measure.

The analysis also compared food inflation with headline inflation to determine:

- The number of comparable months in which food inflation exceeded headline inflation.
- The percentage of comparable months in which food inflation was higher.
- The average difference between food and headline inflation.
- The largest observed difference and its corresponding date.

The highest observed year-on-year inflation rates for the All Items, Food and Core measures occurred in January 1996.

January 1996 is the first available year-on-year observation because the CPI dataset begins in January 1995. Therefore, these values represent the highest observations within the available study period, not necessarily Nigeria's all-time historical inflation peaks.

## 8. Expenditure Category Analysis

The 13 expenditure categories were compared using their October 2026 year-on-year inflation rates.

The categories were ranked from highest to lowest inflation.

This analysis identifies which expenditure categories recorded the highest and lowest observed price increases as of October 2026.

Category inflation rates represent price changes within individual expenditure categories. They do not represent weighted contributions to headline inflation.

The ranking is available at:

`data/processed/final_category_inflation_ranking.csv`

## 9. Real Minimum Wage Analysis

The minimum wage dataset contains three statutory monthly wage rates:

| Monthly Assignment Period | Monthly Minimum Wage |
|---|---:|
| March 2011 | ₦18,000 |
| April 2019 | ₦30,000 |
| July 2024 | ₦70,000 |

The corresponding statutory commencement dates are:

- 15 March 2011 — ₦18,000.
- 18 April 2019 — ₦30,000.
- 29 July 2024 — ₦70,000.

The dataset uses the calendar month assigned to each wage change rather than the exact legal commencement date.

A monthly statutory minimum-wage timeline was constructed from March 2011 to October 2026.

Each wage rate was applied from its assigned calendar month until the month preceding the next statutory wage adjustment.

**Monthly assignment limitation:** The analysis does not prorate wage changes within a month. For example, the ₦70,000 rate is assigned to the July 2024 monthly observation, although the corresponding statutory commencement date was 29 July 2024. This is a monthly approximation rather than an exact calculation of wages earned during each calendar month.

The national All Items CPI series was used to adjust nominal minimum wage values for changes in consumer prices.

March 2011 was selected as the baseline period.

The inflation-adjusted real minimum wage was calculated as:

Real Wage = Nominal Wage × (Baseline CPI / Current CPI)

Where:

- Baseline CPI represents the All Items CPI for March 2011.
- Current CPI represents the corresponding monthly All Items CPI value.

The purchasing power index was calculated as:

Purchasing Power Index = (Current Real Wage / Baseline Real Wage) × 100

The percentage change in purchasing power was calculated relative to the March 2011 baseline.

Real wage estimates are expressed in March 2011 naira.

This analysis provides a CPI-adjusted statutory minimum-wage proxy. It does not establish the actual wages received by every worker or directly measure household poverty, disposable income or affordability.

## 10. Software and Tools

The project used:

- Python 3.13.4
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL
- Microsoft Excel
- Visual Studio Code
- Git and GitHub

## 11. Limitations

The analysis has several limitations:

- CPI measures changes in consumer prices, not individual household expenditure.
- Category inflation rates are not weighted contributions to headline inflation.
- Statutory minimum wage rates do not establish the actual wages received by every worker.
- The real minimum wage is a CPI-adjusted statutory wage proxy.
- The monthly wage assignment method does not prorate changes within a calendar month.
- The analysis does not directly measure household poverty, disposable income or affordability.
- Historical averages are arithmetic means of available monthly observations, not weighted averages.
- The study's historical conclusions are limited to the available CPI coverage and source data.

## 12. Reproducibility

The project's Python scripts are stored in the `src/` directory.

The scripts cover:

- CPI extraction.
- Source workbook inspection and validation.
- Processed data validation.
- Inflation rate calculation.
- Historical inflation analysis.
- Expenditure category analysis.
- Minimum wage dataset creation.
- Real minimum wage analysis.
- Final analytical summary generation.

The project is organised as follows:

- `data/processed/` — Extracted, cleaned and calculated datasets.
- `src/` — Main processing and analytical scripts.
- `src/validation/` — Source data inspection and validation scripts.
- `src/exploration/` — Additional exploratory analysis.
- `visuals/` — Generated charts and visualisations.
- `reports/` — Analytical reports and summaries.

The original NBS workbooks are excluded from the GitHub repository pending redistribution review.

Users reproducing the extraction and source-validation stages must obtain the relevant original workbooks separately from the NBS Microdata Catalog and place them in the expected local project directories.

The processed datasets and analytical outputs are included separately to support examination of the project's findings without requiring the original workbooks.