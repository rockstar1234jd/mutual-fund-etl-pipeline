## 08_investor_transactions.csv

### Cleaning Performed
- Converted `transaction_date` to datetime format.
- Removed duplicate records.
- Validated that all `amount_inr` values are greater than zero.
- Standardized `transaction_type` values (SIP, Lumpsum, Redemption).
- Standardized `kyc_status` values.

### Results
- Verified KYC Records: 30,146
- Pending KYC Records: 2,632
- Final Records After Cleaning: 32,778

### Conclusion
The dataset was found to be largely clean and consistent. All transaction amounts were valid, transaction types were standardized, and KYC statuses were verified for further analytical processing.

# Data Dictionary

## Project: Mutual Fund Analytics & ETL Pipeline

---

## 01_fund_master

**Source:** 01_fund_master.csv

| Column Name        | Data Type | Description                         |
| ------------------ | --------- | ----------------------------------- |
| amfi_code          | INTEGER   | Unique AMFI scheme identifier       |
| fund_house         | TEXT      | Mutual fund company name            |
| scheme_name        | TEXT      | Mutual fund scheme name             |
| category           | TEXT      | Fund category                       |
| sub_category       | TEXT      | Fund sub-category                   |
| plan               | TEXT      | Direct or Regular plan              |
| launch_date        | DATE      | Scheme launch date                  |
| benchmark          | TEXT      | Benchmark index used for comparison |
| expense_ratio_pct  | REAL      | Expense ratio percentage            |
| exit_load_pct      | REAL      | Exit load percentage                |
| min_sip_amount     | REAL      | Minimum SIP investment amount       |
| min_lumpsum_amount | REAL      | Minimum lump sum investment amount  |
| fund_manager       | TEXT      | Fund manager name                   |
| risk_category      | TEXT      | Risk classification                 |
| sebi_category_code | TEXT      | SEBI category code                  |

---

## 02_nav_history

**Source:** 02_nav_history.csv

| Column Name | Data Type | Description                   |
| ----------- | --------- | ----------------------------- |
| amfi_code   | INTEGER   | Unique AMFI scheme identifier |
| date        | DATE      | NAV date                      |
| nav         | REAL      | Net Asset Value               |

---

## 03_aum_by_fund_house

**Source:** 03_aum_by_fund_house.csv

| Column Name             | Data Type | Description                                               |
| ----------------------- | --------- | --------------------------------------------------------- |
| *Refer dataset columns* | Various   | Assets Under Management information grouped by fund house |

---

## 04_monthly_sip_inflows

**Source:** 04_monthly_sip_inflows.csv

| Column Name             | Data Type | Description                   |
| ----------------------- | --------- | ----------------------------- |
| *Refer dataset columns* | Various   | Monthly SIP inflow statistics |

---

## 05_category_inflows

**Source:** 05_category_inflows.csv

| Column Name             | Data Type | Description                                  |
| ----------------------- | --------- | -------------------------------------------- |
| *Refer dataset columns* | Various   | Category-wise inflow and outflow information |

---

## 06_industry_folio_count

**Source:** 06_industry_folio_count.csv

| Column Name             | Data Type | Description                                                |
| ----------------------- | --------- | ---------------------------------------------------------- |
| *Refer dataset columns* | Various   | Industry folio count and investor participation statistics |

---

## 07_scheme_performance

**Source:** 07_scheme_performance.csv

| Column Name        | Data Type | Description                          |
| ------------------ | --------- | ------------------------------------ |
| amfi_code          | INTEGER   | Unique AMFI scheme identifier        |
| scheme_name        | TEXT      | Mutual fund scheme name              |
| fund_house         | TEXT      | Fund house name                      |
| category           | TEXT      | Fund category                        |
| plan               | TEXT      | Direct or Regular plan               |
| return_1yr_pct     | REAL      | 1-Year return percentage             |
| return_3yr_pct     | REAL      | 3-Year return percentage             |
| return_5yr_pct     | REAL      | 5-Year return percentage             |
| benchmark_3yr_pct  | REAL      | Benchmark return percentage          |
| alpha              | REAL      | Alpha performance metric             |
| beta               | REAL      | Beta risk metric                     |
| sharpe_ratio       | REAL      | Risk-adjusted return metric          |
| sortino_ratio      | REAL      | Downside risk-adjusted return metric |
| std_dev_ann_pct    | REAL      | Annualized volatility                |
| max_drawdown_pct   | REAL      | Maximum drawdown percentage          |
| aum_crore          | REAL      | Assets Under Management (₹ Crore)    |
| expense_ratio_pct  | REAL      | Expense ratio percentage             |
| morningstar_rating | INTEGER   | Morningstar fund rating              |
| risk_grade         | TEXT      | Risk grade classification            |

---

## 08_investor_transactions

**Source:** 08_investor_transactions.csv

| Column Name        | Data Type | Description                   |
| ------------------ | --------- | ----------------------------- |
| investor_id        | TEXT      | Unique investor identifier    |
| transaction_date   | DATE      | Date of transaction           |
| amfi_code          | INTEGER   | Mutual fund scheme identifier |
| transaction_type   | TEXT      | SIP, Lumpsum, or Redemption   |
| amount_inr         | REAL      | Transaction amount in INR     |
| state              | TEXT      | Investor state                |
| city               | TEXT      | Investor city                 |
| city_tier          | TEXT      | Tier classification of city   |
| age_group          | TEXT      | Investor age group            |
| gender             | TEXT      | Investor gender               |
| annual_income_lakh | REAL      | Annual income in lakhs        |
| payment_mode       | TEXT      | Transaction payment mode      |
| kyc_status         | TEXT      | KYC verification status       |

---

## 09_portfolio_holdings

**Source:** 09_portfolio_holdings.csv

| Column Name             | Data Type | Description                               |
| ----------------------- | --------- | ----------------------------------------- |
| *Refer dataset columns* | Various   | Portfolio holdings and allocation details |

---

## 10_benchmark_indices

**Source:** 10_benchmark_indices.csv

| Column Name             | Data Type | Description                      |
| ----------------------- | --------- | -------------------------------- |
| *Refer dataset columns* | Various   | Benchmark index performance data |

---

## Data Cleaning Summary

* Parsed date columns into datetime format.
* Removed duplicate records.
* Validated NAV values greater than zero.
* Standardized transaction types.
* Standardized KYC status values.
* Validated performance metrics and expense ratios.
* Exported cleaned datasets to `data/processed/`.
* Loaded cleaned datasets into SQLite database (`bluestock_mf.db`).

---

## Database Information

**Database Name:** bluestock_mf.db

**Database Type:** SQLite

**Total Tables Loaded:** 16

* 10 Original Datasets
* 6 Live NAV Datasets fetched from MFAPI

This database serves as the central repository for ETL processing, analytics, reporting, and dashboard development.
