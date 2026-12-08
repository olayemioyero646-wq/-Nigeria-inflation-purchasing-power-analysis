# Inflation and the Erosion of Purchasing Power in Nigeria (1995–2026)

An exploratory data analysis project examining historical inflation trends in Nigeria, differences in consumer price movements across expenditure categories, and changes in the purchasing power represented by the statutory national minimum wage.

## Project Overview

Inflation affects the prices of goods and services, influencing the purchasing power of money over time.

This project analyses Nigeria's Consumer Price Index (CPI) data from January 1995 to October 2026 to investigate:

- Historical headline, food and core inflation trends.
- How frequently food inflation exceeded headline inflation.
- Differences in inflation across 13 expenditure categories.
- Changes in the CPI-adjusted value of the statutory national minimum wage.

## Research Question

How have consumer prices in Nigeria changed between 1995 and 2026, which expenditure categories experienced the highest inflation, and how has inflation affected the purchasing power represented by the statutory national minimum wage?

## Project Objectives

1. Examine historical trends in headline, food and core inflation.
2. Compare food inflation with headline inflation.
3. Identify expenditure categories with the highest and lowest year-on-year inflation rates as of October 2026.
4. Analyse changes in nominal statutory minimum wage and estimate its inflation-adjusted real value.
5. Communicate the findings through data visualisations and analytical summaries.

## Key Findings

### 1. Historical Inflation Trends

| Measure | Historical Average YoY | October 2026 YoY |
|---|---:|---:|
| Headline inflation | 14.30% | 14.06% |
| Food inflation | 15.03% | 19.13% |
| Core inflation | 12.22% | 10.78% |

Food inflation recorded the highest historical average among the three measures and remained above headline and core inflation in October 2026.

![Headline, Food and Core Inflation Trends](visuals/headline_food_core_inflation.png)

*Figure 1: Historical movements in headline, food and core inflation in Nigeria.*

### 2. Food Inflation Compared with Headline Inflation

- Comparable monthly observations: 370.
- Months food inflation exceeded headline inflation: 243.
- Percentage of comparable observations: 65.68%.
- Average food–headline inflation gap: 0.73 percentage points.
- Largest observed gap: 20.42 percentage points in September 2001.

Food inflation exceeded headline inflation in approximately two-thirds of the comparable observations examined.

### 3. Expenditure Category Analysis

The highest year-on-year inflation rates in October 2026 were:

| Expenditure Category | YoY Inflation |
|---|---:|
| Restaurants and Accommodation Services | 18.73% |
| Food and Non-Alcoholic Beverages | 18.64% |
| Housing, Water, Electricity, Gas and Other Fuels | 14.97% |

Clothing and Footwear recorded the lowest rate at 0.40%.

![October 2026 Category Inflation](visuals/category_inflation_october_2026.png)

*Figure 2: Year-on-year inflation rates across 13 expenditure categories in October 2026.*

These figures represent category-level inflation rates, not the weighted contributions of individual categories to headline inflation.

### 4. Real Minimum Wage and Purchasing Power

| Indicator | Value |
|---|---:|
| March 2011 statutory minimum wage | ₦18,000 |
| October 2026 statutory minimum wage | ₦70,000 |
| October 2026 CPI-adjusted value | ₦7,393.74 |
| Change in real value | -58.92% |
| October 2026 purchasing power index | 41.08 |

Although the nominal statutory minimum wage increased from ₦18,000 to ₦70,000, its CPI-adjusted value declined by 58.92% relative to the March 2011 baseline.

![Nominal versus Real Minimum Wage](visuals/nominal_vs_real_minimum_wage.png)

*Figure 3: Comparison of nominal statutory minimum wage and its CPI-adjusted real value.*

The real minimum wage is a CPI-adjusted statutory wage proxy. It does not establish the actual earnings of every Nigerian worker or directly measure household affordability, poverty or living standards.

## Data Source

The primary data source is the National Bureau of Statistics (NBS) Consumer Price Index collection.

**Source:** [NBS Microdata Catalog — Consumer Price Index](https://microdata.nigerianstat.gov.ng/index.php/catalog/154)

- Geographic focus: Nigeria.
- Study period: January 1995 – October 2026.
- CPI reference base: 2024 = 100.
- Processed dataset: 6,249 records across 25 CPI measures.

The original NBS workbooks are not included in this repository. Users wishing to reproduce the extraction process must obtain the source workbooks separately from the NBS catalogue.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Microsoft Excel
- Git and GitHub

## Methodology

The project follows a structured data analysis workflow:

1. Data sourcing and collection.
2. Excel workbook inspection.
3. Data extraction and transformation.
4. Data validation and quality assessment.
5. Inflation rate calculations.
6. Historical trend analysis.
7. Expenditure category comparison.
8. Real minimum wage analysis.
9. Reporting and visualisation.

Month-on-month and year-on-year inflation rates were calculated using CPI index values.

The real minimum wage was estimated by adjusting statutory wage rates using the All Items CPI series, with March 2011 as the baseline.

Statutory wage changes were assigned to their respective calendar months: March 2011, April 2019 and July 2024. The analysis applies each revised wage to the entire assigned month without prorating changes within a month. In particular, the July 2024 observation applies the ₦70,000 rate to the full month, although the 2024 Amendment Act was signed on 29 July 2024. This is a monthly analytical approximation.

Historical inflation averages are arithmetic means of available monthly observations.

For further details, see [METHODOLOGY.md](METHODOLOGY.md).

## Project Structure

```text
retail-business-analysis/
│
├── data/
│   ├── raw/
│   │   └── nbs_cpi/
│   └── processed/
│
├── notebooks/
│
├── reports/
│
├── sql/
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

## Repository Outputs

The repository contains:

- Processed CPI dataset.
- Calculated inflation rates.
- CPI data quality and coverage reports.
- Historical inflation trend analysis.
- Food versus headline inflation comparison.
- Expenditure category rankings.
- Real minimum wage analysis.
- Analytical visualisations.
- Final project report.
- Methodology documentation.
- Data dictionary.
- Python scripts for extraction, validation and analysis.

The full report is available at [reports/final_project_report.md](reports/final_project_report.md).

## Limitations

- CPI measures changes in consumer prices, not individual household expenditure.
- Category inflation rates are not weighted contributions to headline inflation.
- Statutory minimum wage rates do not establish actual wages received by every worker.
- The real minimum wage is a CPI-adjusted statutory wage proxy.
- The project does not directly measure household poverty, disposable income or affordability.
- Historical averages are arithmetic averages of available monthly observations.
- The highest observed inflation rates refer to the available dataset, not necessarily all-time historical records.
- The minimum wage analysis uses monthly assignment periods and does not prorate wage changes within a month.

## Conclusion

The analysis shows that food inflation frequently exceeded headline inflation during the period examined, while expenditure categories experienced different rates of price increases.

It also demonstrates that nominal statutory wage increases do not necessarily translate into equivalent improvements in purchasing power. The CPI-adjusted minimum wage analysis highlights the erosion of the purchasing power represented by the statutory wage relative to the March 2011 baseline.

Overall, the project demonstrates the importance of examining inflation beyond headline figures and evaluating nominal economic indicators in real terms.

---

**Project:** Nigeria Inflation and Purchasing Power Analysis  
**Geographic Focus:** Nigeria  
**Study Period:** January 1995 – October 2026  
**Primary Data Source:** National Bureau of Statistics