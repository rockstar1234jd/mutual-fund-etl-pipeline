# Mutual Fund Analytics Platform
## Final Project Report

**Domain:** Data Analytics / FinTech

**Tools Used:** Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite, SQL, Jupyter Notebook, Power BI, GitHub

**Project Duration:** 7-Day Capstone Project

---

## Table of Contents
1. Executive Summary
2. Problem Statement
3. Objectives
4. Dataset Description
5. Project Architecture
6. ETL Pipeline
7. Data Cleaning Methodology
8. Database Design
9. Exploratory Data Analysis
10. Performance Analytics
11. Dashboard Development
12. Advanced Analytics
13. Key Findings
14. Recommendations
15. Limitations
16. Future Scope
17. Conclusion

---

## 1. Executive Summary

The Mutual Fund Analytics Platform is a complete end-to-end analytics capstone designed to transform raw mutual fund datasets into actionable investment intelligence. The project combines data engineering, statistical analysis, risk evaluation, and dashboard visualization to create a unified analytical ecosystem for mutual fund performance monitoring and investor behavior analysis.

The platform was built over seven days and covers the full workflow from data ingestion to final presentation. It integrates multiple datasets such as fund master information, NAV history, AUM trends, SIP inflows, category inflows, investor transactions, portfolio holdings, benchmark indices, and scheme performance metrics. The processed data was stored in SQLite and analyzed using Python-based notebooks and a Power BI dashboard.

The final solution supports analysis across industry trends, fund performance, investor segmentation, risk-adjusted return metrics, and advanced portfolio concentration measures. It also includes a fund recommender logic that helps identify schemes aligned with investor preferences and risk profiles. The project demonstrates practical FinTech analytics skills and reflects industry-relevant data handling, modeling, and visualization practices.

---

## 2. Problem Statement

Mutual fund investors and analysts often face fragmented data, inconsistent reporting formats, and limited visibility into risk-adjusted performance. Raw datasets are typically spread across multiple sources and require significant cleaning, harmonization, and transformation before they can support meaningful analysis.

The problem addressed by this project is the lack of a structured analytics pipeline that can consolidate mutual fund information into a single, reliable, and insight-driven platform. The objective is to build a solution that enables performance evaluation, investor pattern analysis, fund comparison, and dashboard-based decision support using a reproducible and scalable workflow.

---

## 3. Objectives

The project was designed with the following objectives:

- Build an automated ETL pipeline for mutual fund datasets.
- Clean and standardize data to improve analytical reliability.
- Design a SQLite database for structured storage and query execution.
- Perform exploratory data analysis on fund, investor, and market trends.
- Evaluate mutual funds using performance and risk metrics.
- Develop a Power BI dashboard for business and management reporting.
- Implement advanced analytics such as CVaR, rolling Sharpe Ratio, investor cohorts, SIP continuity, and HHI sector concentration.
- Build a fund recommender to support decision-making.
- Document the process in a professional report format suitable for academic evaluation and industry review.

---

## 4. Dataset Description

The project used ten core datasets covering fund metadata, market history, fund house AUM, inflow patterns, portfolio allocation, and investor transactions.

### 4.1 Fund Master
Contains master-level scheme attributes such as AMFI code, fund house, scheme name, category, sub-category, benchmark, risk classification, expense ratio, and minimum investment amounts.

### 4.2 NAV History
Contains date-wise Net Asset Value records used for return computation, NAV trend analysis, and performance benchmarking.

### 4.3 AUM by Fund House
Provides asset under management information by fund house, enabling industry-wide comparison and scale analysis.

### 4.4 Monthly SIP Inflows
Captures monthly systematic investment plan inflows for trend analysis and recurring investment behavior.

### 4.5 Category Inflows
Shows category-level inflow and outflow patterns for identifying investor preference shifts across fund categories.

### 4.6 Industry Folio Count
Represents investor participation levels and folio growth across the mutual fund industry.

### 4.7 Scheme Performance
Contains precomputed return and risk metrics such as CAGR, alpha, beta, Sharpe Ratio, Sortino Ratio, standard deviation, and maximum drawdown.

### 4.8 Investor Transactions
Contains transaction-level records including investor demographics, transaction type, amount, payment mode, and KYC status.

### 4.9 Portfolio Holdings
Provides scheme-level holdings and allocation data used in concentration and sector exposure analysis.

### 4.10 Benchmark Indices
Contains benchmark performance series used for relative return comparison and alpha/beta estimation.

---

## 5. Project Architecture

The platform follows a layered analytics architecture:

1. Raw Data Layer: Source CSV files were ingested from the data/raw directory.
2. Processing Layer: Data quality checks, type conversions, and standardization were applied using Python and Pandas.
3. Storage Layer: Cleaned outputs were stored in data/processed and loaded into SQLite.
4. Analytics Layer: SQL queries and Python notebooks were used to compute metrics and generate insights.
5. Visualization Layer: Power BI was used to build an interactive dashboard for business users.
6. Reporting Layer: Final documentation and summary artifacts were prepared for submission.

This architecture ensured traceability from raw data to final dashboards and made the project easier to audit, reproduce, and extend.

---

## 6. ETL Pipeline

The ETL pipeline was responsible for extracting raw datasets, transforming them into analysis-ready formats, and loading them into a relational database.

### 6.1 Extract
The source data was collected from multiple CSV files representing fund master data, NAV history, investor behavior, and benchmark values.

### 6.2 Transform
Transformation included date parsing, duplicate removal, missing value checks, numeric validation, text standardization, and field normalization. The pipeline also aligned column names and ensured that all records were compatible with downstream SQL analysis.

### 6.3 Load
The cleaned datasets were loaded into SQLite to support fast querying, joins, aggregations, and reusable analytical views.

The ETL workflow was implemented in a modular way so that each dataset could be processed independently and validated before integration.

---

## 7. Data Cleaning Methodology

The cleaning process focused on improving quality, consistency, and usability.

### Key Cleaning Operations
- Removed duplicate rows.
- Converted date fields into datetime format.
- Standardized text values such as transaction types and KYC status.
- Validated that NAV and amount fields were positive.
- Ensured consistent data types across numeric and categorical variables.
- Verified column-level integrity before database loading.

### Data Quality Controls
- Duplicate detection to prevent double counting.
- Schema checks to maintain analytical consistency.
- Range validation for return, expense ratio, and transaction values.
- Standardization of categorical labels for better grouping and filtering.

The result was a cleaner, more reliable dataset foundation for analytics and dashboarding.

---

## 8. Database Design

SQLite was used as the central analytical database because it is lightweight, portable, and suitable for capstone-scale analytics.

### Design Principles
- Normalized storage of distinct source datasets.
- Common scheme identifier used as a join key across tables.
- Separation of raw, cleaned, and analytical tables where needed.
- Query-friendly structure to support aggregation and metric computation.

### Advantages of the Design
- Reduced manual file handling.
- Enabled SQL-based joins between master, performance, and transaction tables.
- Improved reproducibility across notebooks and scripts.
- Supported performance analysis, reporting, and validation queries from a single source of truth.

The database served as the backbone for analysis and dashboard data modeling.

---

## 9. Exploratory Data Analysis

EDA was performed to understand the structure, distribution, and behavior of the mutual fund datasets.

### EDA Themes
- AUM trend analysis across fund houses and categories.
- SIP inflow behavior over time.
- Category inflow and outflow movements.
- Investor demographic segmentation by age, gender, city tier, and income.
- Fund house and scheme concentration patterns.
- NAV movement and return variability.

### Visualizations Used
- Line charts for trend analysis.
- Bar charts for category and fund comparison.
- Heatmaps for relationship exploration.
- Distribution plots for transaction and performance variables.
- Comparative visuals for fund ranking and AUM concentration.

### Outcome of EDA
EDA helped identify the dominant fund categories, recurring investment trends, and investor segmentation patterns. It also revealed how market conditions and fund characteristics relate to scheme popularity and performance.

---

## 10. Performance Analytics

The performance layer measured fund quality using both return and risk dimensions.

### Metrics Calculated
- CAGR: Compound annual growth rate for long-term return measurement.
- Sharpe Ratio: Risk-adjusted return using volatility as the risk factor.
- Alpha: Excess return over benchmark expectation.
- Beta: Sensitivity to benchmark movement.
- Maximum Drawdown: Largest observed peak-to-trough decline.
- VaR: Value at Risk for downside estimation.
- Fund Scorecard: Composite scoring model for scheme ranking.

### Analytical Approach
The metrics were calculated using historical NAV and benchmark data. Funds were compared on both absolute and relative performance. The scorecard combined return, volatility, drawdown, and benchmark behavior to create a more balanced performance view.

### Resulting Insight
The analysis made it possible to distinguish between high-return funds and genuinely efficient funds by incorporating risk and consistency into the evaluation process.

---

## 11. Dashboard Development

A Power BI dashboard was developed to present the analytics in an interactive and decision-friendly format.

### Dashboard Sections
- Industry Overview: Market-level snapshots and aggregate indicators.
- Fund Performance: Scheme ranking, return comparison, and risk metrics.
- Investor Analytics: Segmentation by age group, city tier, gender, and income.
- SIP and Market Trends: Trend visualization for recurring investments and market behavior.

### Dashboard Features
- KPI cards for summary metrics.
- Slicers for category, fund house, risk class, and time period.
- Interactive charts for drill-down analysis.
- Clean layout for executive reporting and presentation use.

### Dashboard Value
The dashboard converted the analytical findings into a business-ready visual interface that can be used by analysts, reviewers, and non-technical stakeholders.

---

## 12. Advanced Analytics

Advanced analytics extended the project beyond core performance reporting and enabled deeper investment intelligence.

### 12.1 Historical VaR
Historical simulation was used to estimate downside risk based on actual return distributions.

### 12.2 CVaR
Conditional Value at Risk was calculated to estimate expected losses beyond the VaR threshold.

### 12.3 Rolling 90-Day Sharpe Ratio
Rolling Sharpe helped track time-varying risk-adjusted performance and identify stability trends.

### 12.4 Investor Cohort Analysis
Investor cohorts were studied to understand behavior across joining periods and transaction patterns.

### 12.5 SIP Continuity Analysis
This analysis measured retention and consistency in SIP investing behavior.

### 12.6 Fund Recommender
The recommender logic suggested schemes based on performance, risk, category fit, and portfolio characteristics.

### 12.7 HHI Sector Concentration Analysis
The Herfindahl-Hirschman Index was used to measure portfolio concentration and sector exposure risk.

These advanced methods strengthened the analytical depth of the project and demonstrated the ability to move from descriptive reporting to decision support modeling.

---

## 13. Key Findings

- Mutual fund performance should be assessed using both return and risk metrics, not return alone.
- SIP inflows and category inflows showed strong recurring investment behavior in selected fund categories.
- Investor behavior varied significantly across city tiers, age groups, and income segments.
- Some funds delivered strong returns but also exhibited elevated volatility and drawdown risk.
- Rolling Sharpe and CVaR provided a clearer view of consistency and downside exposure than static return metrics.
- Sector concentration analysis indicated that portfolio diversification levels varied meaningfully across schemes.
- Fund house and category trends suggested that investor preference is influenced by both performance perception and distribution strength.

---

## 14. Recommendations

- Investors should compare funds using risk-adjusted metrics such as Sharpe Ratio, alpha, and drawdown, not just raw returns.
- SIP-based investing should be evaluated over time for continuity and discipline rather than short-term performance alone.
- Diversification should be monitored using concentration metrics such as HHI to reduce sector-specific risk.
- Fund selection should be aligned with investor risk appetite, horizon, and category preference.
- Dashboard users should use slicers and ranking views together to avoid over-interpreting a single metric.
- Future fund research should combine historical performance with portfolio composition and investor behavior signals.

---

## 15. Limitations

- The project depends on the quality and completeness of the provided source datasets.
- Historical NAV-based analytics do not fully capture all real-world market frictions or behavioral constraints.
- Some advanced analyses are descriptive and diagnostic rather than predictive.
- The recommender logic is rule-based and not a machine learning recommender system.
- Power BI dashboard behavior depends on the underlying dataset refresh and model design.
- External macroeconomic factors and fund-specific operational events were not modeled directly.

---

## 16. Future Scope

- Add predictive modeling for fund performance forecasting.
- Integrate real-time market feeds and automated refresh pipelines.
- Expand investor profiling with more behavioral and retention features.
- Build a machine learning-based recommender for personalized fund suggestions.
- Add scenario analysis for stress testing and portfolio allocation planning.
- Publish the dashboard through a cloud-based reporting environment.
- Extend the data model with additional market indicators and macroeconomic variables.

---

## 17. Conclusion

The Mutual Fund Analytics Platform successfully demonstrates a complete analytics workflow for FinTech and investment reporting. The project integrates ETL, relational storage, exploratory analysis, risk measurement, advanced analytics, and dashboard visualization into a single structured solution.

By combining technical depth with business-oriented presentation, the platform provides a practical framework for mutual fund analysis and decision support. The project is suitable for academic evaluation, internship submission, and portfolio presentation because it reflects both analytical rigor and applied problem-solving.

---

## Appendix: Supporting Outputs

- SQLite database file
- Cleaned datasets in data/processed/
- Power BI dashboard file
- Performance reports and charts
- Validation report
- Final report and presentation materials
