# Mutual Fund Analytics Platform

An end-to-end FinTech analytics capstone that combines data ingestion, cleaning, SQL storage, fund-performance analysis, risk metrics, and dashboard reporting in a reproducible workflow.

> **Data and decision-use note:** This is an educational analytics project, not investment advice. Confirm the date, provenance, and completeness of each dataset before using a metric. Historical performance and computed risk measures do not guarantee future results.

**Tools:** Python · Pandas · NumPy · SQLite · SQLAlchemy · Matplotlib · Seaborn · Power BI · Jupyter Notebook · GitHub

---

## Project Overview

This capstone follows a structured 7-day analytics workflow:

| Day | Focus |
|-----|-------|
| 1 | ETL pipeline and data ingestion |
| 2 | Data cleaning and SQLite database design |
| 3 | Exploratory data analysis |
| 4 | Performance analytics and fund scorecard |
| 5 | Power BI dashboard development |
| 6 | Advanced analytics (CVaR, rolling Sharpe, HHI, recommender) |
| 7 | Final report, presentation, documentation, and submission |

---

## Features

- Automated ETL pipeline that ingests 16 CSV files and loads them into SQLite
- Cleaned and standardized datasets stored in `data/processed/`
- SQLite database with 16 tables for structured querying and joins
- EDA notebook with descriptive statistics, trend charts, and investor segmentation
- Performance analytics notebook: CAGR, Sharpe Ratio, Alpha, Beta, Max Drawdown, VaR
- Interactive Power BI dashboard with 4 report pages and KPI cards
- Advanced analytics: CVaR, rolling 90-day Sharpe, investor cohorts, SIP continuity, HHI sector concentration, fund recommender
- Professional final report and 12-slide presentation for academic and industry review

---

## Repository Structure

```
mutual-fund-analysis/
├── README.md                          ← This file
├── requirements.txt                   ← Python dependencies
│
├── data/
│   ├── raw/                           ← Original source CSV files (16 files)
│   ├── processed/                     ← Cleaned and transformed datasets (16 files)
│   └── db/
│       └── bluestock_mf.db            ← SQLite analytical database
│
├── notebooks/
│   ├── 02_data_cleaning.ipynb         ← Data cleaning walkthrough
│   ├── 03_eda_analysis.ipynb          ← Exploratory data analysis
│   ├── 04_performance_analytics.ipynb ← CAGR, Sharpe, Alpha, Beta, VaR
│   └── 05_advanced_analytics.ipynb   ← CVaR, HHI, rolling Sharpe, recommender
│
├── scripts/
│   ├── run_pipeline.py                ← Master execution script (run this first)
│   ├── data_ingestion.py              ← Raw file profiling
│   ├── data_cleaning.py               ← NAV history cleaning
│   ├── clean_investor_transactions.py ← Investor transactions cleaning
│   ├── clean_remaining_files.py       ← Bulk cleaning for remaining datasets
│   ├── check_scheme_performance.py    ← Scheme performance cleaning & validation
│   ├── amfi_validation.py             ← AMFI code cross-dataset validation
│   ├── etl_pipeline.py                ← Load processed CSVs into SQLite
│   ├── check_db.py                    ← Database integrity check
│   ├── live_nav_fetch.py              ← Fetch live NAV from MFAPI
│   ├── fund_master_exploration.py     ← Fund master descriptive summary
│   ├── recommender.py                 ← Rule-based fund recommender
│   └── run_quires.py                  ← Analytical SQL queries
│
├── sql/
│   ├── schema.sql                     ← Database schema definition
│   └── queries.sql                    ← Reusable analytical queries
│
├── dashboard/
│   └── bluestock_mf_dashboard.pbix    ← Power BI dashboard file
│
└── reports/
    ├── day7_final_project_report.md   ← Full 17-section project report
    ├── day7_presentation_12_slides.md ← 12-slide presentation deck
    ├── Final_Report.pdf               ← PDF version of final report
    ├── fund_scorecard.csv             ← Composite scores for 40 funds
    ├── alpha_beta.csv                 ← Alpha and Beta for 40 funds
    ├── var_cvar_report.csv            ← VaR and CVaR for 40 funds
    ├── hhi_report.csv                 ← HHI sector concentration (34 funds)
    ├── data_dictionary.md             ← Schema documentation for all datasets
    ├── amfi_validation_report.md      ← AMFI code validation results
    ├── fund_master_summary.md         ← Fund master descriptive summary
    ├── final_submission_checklist.md  ← Submission readiness checklist
    └── *.png                          ← Charts and visual outputs
```

---

## Datasets

| # | File | Description | Records |
|---|------|-------------|---------|
| 01 | fund_master | 40 schemes across 10 fund houses | 40 |
| 02 | nav_history | Daily NAV time series | ~14,600 |
| 03 | aum_by_fund_house | AUM trends by fund house | — |
| 04 | monthly_sip_inflows | Monthly SIP inflow data | — |
| 05 | category_inflows | Category-level inflow/outflow | — |
| 06 | industry_folio_count | Investor folio participation | — |
| 07 | scheme_performance | CAGR, alpha, beta, Sharpe, Sortino, drawdown | 40 |
| 08 | investor_transactions | Transaction records with demographics | 32,778 |
| 09 | portfolio_holdings | Scheme-level sector allocations | — |
| 10 | benchmark_indices | Benchmark performance series | — |
| +6 | Live NAV (Axis, HDFC, ICICI, Kotak, Nippon, SBI) | Fetched via MFAPI | — |

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/adityasah7890/mutual-fund-analysis.git
cd mutual-fund-analysis
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run the ETL Pipeline

Run the master script from the project root to execute the full pipeline:

```bash
python scripts/run_pipeline.py
```

This will:
1. Profile all raw CSV files
2. Clean NAV history, investor transactions, scheme performance, and remaining files
3. Validate AMFI codes across datasets
4. Load all cleaned data into the SQLite database
5. Run a database integrity check
6. Execute analytical SQL queries

To run individual steps:

```bash
python scripts/data_ingestion.py          # Profile raw files
python scripts/data_cleaning.py           # Clean NAV history
python scripts/clean_investor_transactions.py
python scripts/check_scheme_performance.py
python scripts/clean_remaining_files.py
python scripts/amfi_validation.py
python scripts/etl_pipeline.py            # Load into SQLite
python scripts/check_db.py                # Verify database
python scripts/live_nav_fetch.py          # Fetch live NAV data
```

---

## How to Run the Notebooks

Open notebooks in the following order for a full analytical walkthrough:

```bash
jupyter notebook notebooks/02_data_cleaning.ipynb
jupyter notebook notebooks/03_eda_analysis.ipynb
jupyter notebook notebooks/04_performance_analytics.ipynb
jupyter notebook notebooks/05_advanced_analytics.ipynb
```

---

## How to Open the Dashboard

1. Install [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free).
2. Open `dashboard/bluestock_mf_dashboard.pbix`.
3. Use the slicers to filter by category, fund house, risk class, or time period.

Dashboard pages:
- **Industry Overview** — aggregate KPIs and market-level indicators
- **Fund Performance** — scheme ranking, CAGR, Sharpe, and drawdown comparison
- **Investor Analytics** — segmentation by age group, city tier, gender, income
- **SIP & Market Trends** — recurring investment behavior and market trend analysis

---

## Key Results

| Metric | Insight |
|--------|---------|
| Top Composite Score | AMFI 120505 — Score 86.5, CAGR 32.8%, Sharpe 1.18 |
| Highest Sharpe | AMFI 148567 — Sharpe 1.45, CAGR 30.9% |
| Best Alpha | AMFI 149324 — Alpha 0.296, CAGR 32.3% |
| Portfolio Concentration | ~50% of funds are Highly Concentrated (HHI ≥ 0.20) |
| AMFI Code Validation | 40/40 scheme codes matched between fund master and NAV history |
| Investor Transactions | 32,778 records; 30,146 KYC verified (92%) |

---

## Reports and Deliverables

| File | Description |
|------|-------------|
| `reports/Final_Report.pdf` | Final project report (15–20 pages) |
| `reports/day7_final_project_report.md` | Markdown version of the full report |
| `reports/day7_presentation_12_slides.md` | 12-slide presentation with speaker notes |
| `reports/fund_scorecard.csv` | Composite fund scoring for all 40 schemes |
| `reports/var_cvar_report.csv` | VaR and CVaR at 95% confidence |
| `reports/hhi_report.csv` | HHI sector concentration classification |
| `dashboard/bluestock_mf_dashboard.pbix` | Interactive Power BI dashboard |

---

## Future Improvements

- Add predictive modeling for NAV forecasting using LSTM or Prophet
- Integrate live market feeds with automated database refresh
- Expand the fund recommender with a machine learning scoring model
- Publish the dashboard to Power BI Service or Tableau Public
- Add scenario analysis and portfolio allocation optimization
- Extend the data model with macroeconomic indicators

---

## License

This project is developed for academic and educational purposes as part of a structured data analytics capstone program.
