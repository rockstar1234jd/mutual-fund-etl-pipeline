# Mutual Fund Analytics Platform
## 12-Slide Presentation Deck

---

## Slide 1: Title Slide
**Title:** Mutual Fund Analytics Platform
**Subtitle:** End-to-End Mutual Fund Analytics Capstone
**Presenter:** Ankit
**Domain:** Data Analytics / FinTech

**Bullet Points:**
- Python, Pandas, SQLite, Power BI-based capstone project
- Seven-day structured analytics workflow
- Focus on performance, investor behavior, and portfolio intelligence

**Speaker Notes:**
Introduce the project as a full mutual fund analytics solution developed for academic and industry-style evaluation. Mention that the platform combines data engineering, analytics, and visualization into a single workflow.

---

## Slide 2: Project Objective
**Bullet Points:**
- Consolidate multiple mutual fund datasets into one analytics platform
- Clean and standardize raw data for reliable reporting
- Measure fund performance and investor activity
- Build a dashboard for business and management review
- Support decision-making with advanced analytics

**Speaker Notes:**
Explain that the objective was not only to analyze data but to build a repeatable pipeline that supports both descriptive and risk-aware investment analysis.

---

## Slide 3: Dataset Overview
**Bullet Points:**
- 10 datasets covering fund, market, and investor information
- Fund Master, NAV History, AUM, SIP inflows, and category inflows
- Investor Transactions and Portfolio Holdings for behavioral analysis
- Benchmark Indices for comparative performance evaluation

**Speaker Notes:**
Describe the diversity of the datasets and how they complement one another. Emphasize that combining fund metadata with time-series and transaction data created a rich analytical foundation.

---

## Slide 4: ETL and Data Cleaning
**Bullet Points:**
- Built ETL pipeline for extraction, transformation, and loading
- Removed duplicates and standardized formats
- Converted date fields and validated numeric values
- Loaded clean data into SQLite for analysis

**Speaker Notes:**
Highlight the importance of cleaning before analysis. Mention that the ETL layer made the project reproducible and ready for downstream SQL and Python workflows.

---

## Slide 5: Database and Analysis Workflow
**Bullet Points:**
- Designed SQLite database for structured storage
- Used SQL for joins, aggregations, and comparison queries
- Connected notebooks to database tables for analysis
- Kept raw, processed, and reporting layers separate

**Speaker Notes:**
Explain that SQLite served as the central analytics store. Note that the structure improved consistency and reduced manual handling of CSV files during analysis.

---

## Slide 6: Exploratory Data Analysis
**Bullet Points:**
- AUM trend analysis across fund houses
- SIP inflow and category inflow analysis
- Investor demographics by age, city tier, gender, and income
- Generated charts and summary statistics

**Speaker Notes:**
Discuss how EDA identified patterns in fund demand and investor behavior. Mention that the visuals helped reveal category-level shifts and concentration patterns.

---

## Slide 7: Performance Analytics
**Bullet Points:**
- Calculated CAGR, Sharpe Ratio, Alpha, Beta, and Max Drawdown
- Estimated VaR for downside risk analysis
- Built a fund scorecard for comparative ranking
- Compared funds against benchmark indices

**Speaker Notes:**
Stress the difference between raw return and risk-adjusted return. Explain that the scorecard helped identify funds that were strong on both performance and consistency.

---

## Slide 8: Power BI Dashboard Overview
**Bullet Points:**
- Industry Overview page
- Fund Performance page
- Investor Analytics page
- SIP and Market Trends page
- KPI cards, slicers, and interactive visuals

**Speaker Notes:**
Introduce the dashboard as the presentation layer of the project. Describe it as a management-friendly interface that allows users to explore the analytics interactively.

---

## Slide 9: Dashboard Discussion
**Bullet Points:**
- Clean visual hierarchy for executive use
- Interactive filtering by category, fund house, and time period
- KPI cards summarizing top metrics
- Supports fast comparison of schemes and investor segments

**Speaker Notes:**
Explain how the dashboard translates complex analysis into a simple business view. Mention that the design supports both high-level review and deeper drill-down analysis.

---

## Slide 10: Advanced Analytics
**Bullet Points:**
- Historical VaR and CVaR
- Rolling 90-day Sharpe Ratio
- Investor cohort analysis
- SIP continuity analysis
- HHI sector concentration analysis
- Fund recommender logic

**Speaker Notes:**
Describe this as the deeper analytical layer of the project. Emphasize that these methods go beyond standard reporting and support decision intelligence.

---

## Slide 11: Key Findings and Recommendations
**Bullet Points:**
- Risk-adjusted metrics are more reliable than return alone
- SIP behavior shows recurring investor discipline
- Diversification levels vary across schemes
- Recommender logic supports scheme shortlist generation

**Speaker Notes:**
Summarize the major insights from the project. Highlight that the most useful conclusions came from combining performance, risk, and investor behavior analysis.

---

## Slide 12: Conclusion and Future Scope
**Bullet Points:**
- Built a complete mutual fund analytics workflow
- Integrated ETL, SQL, Python, and Power BI
- Created a reusable foundation for future financial analytics projects
- Future scope includes predictive modeling and live data refresh

**Speaker Notes:**
Close by stating that the project demonstrates end-to-end analytics capability. Mention that future enhancements could include machine learning, forecasting, and cloud deployment.
