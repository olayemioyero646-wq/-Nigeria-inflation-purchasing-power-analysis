# Project Development Log
## Inflation and the Erosion of Purchasing Power in Nigeria (1995–2026)

This document records the development process, technical decisions, challenges, resolutions and important observations made throughout the project.

It serves as a technical record of the project's development and provides context for its GitHub documentation, LinkedIn presentation and YouTube walkthrough.

## 1. Project Overview

**Project title:** Inflation and the Erosion of Purchasing Power in Nigeria (1995–2026)

**Research question:**

How have consumer prices in Nigeria changed between 1995 and 2026, which expenditure categories experienced the highest inflation, and how has inflation affected the purchasing power represented by the statutory national minimum wage?

**Study period:** January 1995 – October 2026.

**Primary data source:** National Bureau of Statistics (NBS), Nigeria.

**Primary tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, OpenPyXL, Microsoft Excel, Visual Studio Code, Git and GitHub.

## 2. Project Setup and Initial Decisions

### Development Environment

- Operating system: Windows 10.
- Computer: Lenovo ThinkPad X270.
- Python version: Python 3.13.4.
- Primary development environment: Visual Studio Code.
- Terminal: VS Code integrated PowerShell.
- Version control: Git.

### Python Environment

A project-specific virtual environment was created using:

```powershell
python -m venv .venv
```

The environment was activated using:

```powershell
.\.venv\Scripts\Activate.ps1
```

The following Python packages were installed:

- pandas
- openpyxl
- xlrd
- matplotlib
- seaborn
- numpy

Package imports were successfully verified.

### Git Setup

Git was initialized in the project directory and the default branch was renamed to `main`.

The initial commit and GitHub publication remain outstanding.

### Git Ignore Configuration

A `.gitignore` file was created to exclude:

- Python virtual environments.
- Python cache files.
- Environment variables and secrets.
- Jupyter temporary checkpoints.
- Operating-system temporary files.
- VS Code workspace settings.
- Raw NBS CPI workbooks.
- Excel temporary lock files.
- Archived development scripts.

Processed datasets are retained for publication.

## 3. Data Acquisition and Organization

### Primary Source

The National Bureau of Statistics (NBS) Nigeria Microdata Catalog was identified as the primary source of CPI data.

**NBS CPI collection:**

https://microdata.nigerianstat.gov.ng/index.php/catalog/154

### Initial Data Collection

The project initially focused on acquiring recent CPI workbooks covering 2024–2026.

The downloaded workbooks were organized into year-specific folders under:

```text
data/
└── raw/
    └── nbs_cpi/
        ├── 2024/
        ├── 2025/
        └── 2026/
```

The initial collection contained both `.xlsx` and legacy `.xls` formats. The `xlrd` package was installed to support legacy Excel workbook inspection.

### Expansion of the Study Period

The original study period was expanded beyond 2024–2026 after historical CPI data became available in the consolidated NBS workbook.

The final analytical period was established as January 1995 to October 2026.

The consolidated October 2026 workbook contains historical and recent CPI observations and was used as the principal extraction source.

## 4. Data Inspection, Extraction and Validation

### Workbook Inspection

The source workbooks were inspected to identify relevant worksheets, data structures, historical observations and recent CPI measures.

The extraction process used:

- `Table2 (2)` for the historical CPI series.
- `Table2` for recent CPI observations.

Additional inspection and validation scripts were organized under:

`src/validation/`

### Data Extraction

The extraction script:

`src/extract_cpi_data.py`

was used to consolidate the relevant CPI observations into:

`data/processed/national_cpi_long.csv`

The resulting dataset contains:

- 6,249 records.
- 25 CPI measures.
- Eight columns.
- Monthly observations from January 1995 to October 2026.

The CPI series uses the 2024 reference base (2024 = 100).

### Historical Validation

Historical and recent CPI observations were compared across overlapping periods.

Validation results included:

- 17 measures matched across all 11 comparable months from February to December 2024.
- 17 measures matched across 24 comparable months from January 2023 to December 2024.
- 22 measures passed the January 2025 bridge validation.
- Five measures were unavailable in both worksheets for the earlier overlap comparison.

These checks helped assess consistency between the historical and recent CPI series.

### Missing Values and Data Quality

Three expenditure categories contained zero placeholders from January 1995 to September 2001:

- Education Services.
- Information and Communication.
- Restaurants and Accommodation Services.

A total of 243 zero placeholders were treated as unavailable observations rather than valid CPI values.

The usable historical coverage for these categories therefore begins in October 2001.

Imported Food observations were restricted to verified coverage beginning in November 2009.

The processed dataset was checked for duplicate records, missing values within stored observations, non-finite values and non-positive CPI index values.

The validation script is:

`src/validate_processed_data.py`

The coverage report is:

`data/processed/cpi_coverage_report.csv`

## 5. Analytical Development

### Inflation Rate Calculation

The script:

`src/calculate_inflation_rates.py`

was developed to calculate:

- Month-on-month inflation.
- Year-on-year inflation.

The resulting dataset is:

`data/processed/cpi_inflation_rates.csv`

### Historical Inflation Analysis

The script:

`src/analyse_inflation_trends.py`

was used to examine historical headline, food and core inflation trends.

The analysis generated historical summary statistics and the following visualisation:

`visuals/headline_food_core_inflation.png`

### Food Versus Headline Inflation

The project examined how frequently food inflation exceeded headline inflation.

The analysis produced:

- The number of comparable monthly observations.
- The number of months in which food inflation exceeded headline inflation.
- The percentage of comparable months in which food inflation was higher.
- The average difference between both measures.
- The largest observed difference.

The results are stored in:

- `data/processed/food_vs_headline_inflation.csv`
- `data/processed/food_vs_headline_summary.csv`

### Expenditure Category Analysis

The script:

`src/analyse_category_inflation.py`

was used to compare the 13 expenditure categories using their October 2026 year-on-year inflation rates.

The categories were ranked from highest to lowest inflation.

The resulting visualisation is:

`visuals/category_inflation_october_2026.png`

Category inflation rates were interpreted as changes within individual expenditure categories, not weighted contributions to headline inflation.

### Minimum Wage Dataset

The script:

`src/create_minimum_wage_dataset.py`

was developed to construct the statutory monthly minimum wage dataset.

The dataset contains three statutory rates:

| Monthly assignment period | Monthly minimum wage |
|---|---:|
| March 2011 | ₦18,000 |
| April 2019 | ₦30,000 |
| July 2024 | ₦70,000 |

The dataset is:

`data/processed/national_minimum_wage.csv`

The column `effective_month` represents the calendar month assigned to each wage rate, not the exact legal commencement date.

### Real Minimum Wage Analysis

The script:

`src/analyse_real_minimum_wage.py`

was developed to estimate changes in the purchasing power represented by the statutory minimum wage.

The analysis uses the national All Items CPI series and March 2011 as its baseline.

It generates:

- A monthly statutory minimum-wage timeline.
- CPI-adjusted real minimum wage estimates.
- A purchasing power index.
- Percentage change in purchasing power relative to the baseline.

The resulting dataset is:

`data/processed/real_minimum_wage.csv`

The visualisation is:

`visuals/nominal_vs_real_minimum_wage.png`

The analysis uses monthly wage assignments without prorating changes within a calendar month.

The results are a CPI-adjusted statutory wage proxy, not a measure of actual earnings received by every worker.

### Final Analytical Summary

The script:

`src/final_project_analysis.py`

consolidates the principal analytical findings into summary datasets and a text report.

Generated outputs include:

- `final_inflation_summary.csv`
- `food_vs_headline_inflation.csv`
- `food_vs_headline_summary.csv`
- `final_category_inflation_ranking.csv`
- `final_minimum_wage_summary.csv`
- `reports/final_analysis_summary.txt`

## 6. Key Analytical Findings

The completed analysis produced the following findings:

### Headline, Food and Core Inflation

| Measure | Historical average YoY | October 2026 YoY |
|---|---:|---:|
| All Items | 14.30% | 14.06% |
| Food | 15.03% | 19.13% |
| Core | 12.22% | 10.78% |

The highest observed year-on-year inflation values for all three measures occurred in January 1996, the first available year-on-year observation in the dataset.

### Food Versus Headline Inflation

- Comparable months: 370.
- Months food inflation exceeded headline inflation: 243.
- Percentage of comparable months: 65.68%.
- Average food-headline gap: 0.73 percentage points.
- Largest observed gap: 20.42 percentage points in September 2001.

### Expenditure Category Analysis

In October 2026, Restaurants and Accommodation Services recorded the highest category inflation rate at 18.73%, followed by Food and Non-Alcoholic Beverages at 18.64%.

Clothing and Footwear recorded the lowest rate at 0.40%.

### Real Minimum Wage

Between March 2011 and October 2026:

- Baseline nominal monthly wage: ₦18,000.
- Latest nominal monthly wage: ₦70,000.
- Latest inflation-adjusted real wage: approximately ₦7,393.74 in March 2011 naira.
- Latest purchasing power index: 41.08.
- Estimated change in purchasing power: −58.92%.

These estimates describe the CPI-adjusted value of the statutory wage, not the actual earnings of individual workers.

## 7. Project Organization

The project is organized into the following directories:

```text
retail-business-analysis/
│
├── data/
│   ├── raw/
│   │   └── nbs_cpi/
│   └── processed/
│
├── reports/
│
├── src/
│   ├── validation/
│   └── exploration/
│
├── visuals/
│
├── .gitignore
├── README.md
├── METHODOLOGY.md
├── DATA_DICTIONARY.md
└── PROJECT_LOG.md
```

The raw NBS workbooks are excluded from GitHub pending redistribution review. Processed datasets and analytical outputs are retained for publication.

## 8. Current Project Status

| Task | Status |
|---|---|
| Define the research question and objectives | Completed |
| Identify the primary NBS data source | Completed |
| Acquire and inspect source workbooks | Completed |
| Establish the January 1995 – October 2026 study period | Completed |
| Extract and consolidate CPI observations | Completed |
| Validate historical and recent CPI series | Completed |
| Assess historical CPI coverage | Completed |
| Calculate month-on-month and year-on-year inflation | Completed |
| Analyse historical headline, food and core inflation | Completed |
| Compare food and headline inflation | Completed |
| Rank October 2026 expenditure categories | Completed |
| Construct statutory minimum wage dataset | Completed |
| Estimate inflation-adjusted real minimum wage | Completed |
| Generate analytical visualisations | Completed |
| Generate final analytical summary | Completed |
| Review project documentation | In progress |
| Final source-code and repository audit | Pending |
| Git staging and initial commit | Pending |
| GitHub publication | Pending |
| Online repository verification | Pending |
| LinkedIn project publication | Pending |
| YouTube project walkthrough | Pending |

## 9. Remaining Development Tasks

The remaining tasks are:

1. Complete the documentation audit.
2. Verify consistency between the final report, README, methodology and data dictionary.
3. Review source-code organization and repository contents.
4. Confirm that raw source workbooks and temporary files are excluded from Git.
5. Stage and inspect the files intended for publication.
6. Create the initial Git commit.
7. Connect and publish the repository to GitHub.
8. Verify the published repository and its contents.
9. Prepare the LinkedIn project presentation.
10. Develop the YouTube project walkthrough.

The project should only be marked fully complete after GitHub publication and online verification.

---

**Project:** Inflation and the Erosion of Purchasing Power in Nigeria  
**Study Period:** January 1995 – October 2026  
**Primary Source:** National Bureau of Statistics (NBS)