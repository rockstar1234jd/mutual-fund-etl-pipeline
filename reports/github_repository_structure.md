# GitHub Repository Structure

```text
mutual-fund-analysis/
├── README.md
├── requirements.txt
├── dashboard/
│   └── bluestock_mf_dashboard.pbix
├── data/
│   ├── raw/
│   │   ├── 01_fund_master.csv
│   │   ├── 02_nav_history.csv
│   │   ├── 03_aum_by_fund_house.csv
│   │   ├── 04_monthly_sip_inflows.csv
│   │   ├── 05_category_inflows.csv
│   │   ├── 06_industry_folio_count.csv
│   │   ├── 07_scheme_performance.csv
│   │   ├── 08_investor_transactions.csv
│   │   ├── 09_portfolio_holdings.csv
│   │   ├── 10_benchmark_indices.csv
│   │   ├── axis_bluechip_nav.csv
│   │   ├── hdfc_top_100_nav.csv
│   │   ├── icici_bluechip_nav.csv
│   │   ├── kotak_bluechip_nav.csv
│   │   ├── nippon_large_cap_nav.csv
│   │   └── sbi_bluechip_nav.csv
│   └── processed/
│       ├── 01_fund_master_cleaned.csv
│       ├── 02_nav_history_cleaned.csv
│       ├── 03_aum_by_fund_house_cleaned.csv
│       ├── 04_monthly_sip_inflows_cleaned.csv
│       ├── 05_category_inflows_cleaned.csv
│       ├── 06_industry_folio_count_cleaned.csv
│       ├── 07_scheme_performance_cleaned.csv
│       ├── 08_investor_transactions_cleaned.csv
│       ├── 09_portfolio_holdings_cleaned.csv
│       ├── 10_benchmark_indices_cleaned.csv
│       ├── axis_bluechip_nav_cleaned.csv
│       ├── hdfc_top_100_nav_cleaned.csv
│       ├── icici_bluechip_nav_cleaned.csv
│       ├── kotak_bluechip_nav_cleaned.csv
│       ├── nippon_large_cap_nav_cleaned.csv
│       └── sbi_bluechip_nav_cleaned.csv
├── notebooks/
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_analysis.ipynb
│   ├── 04_performance_analytics.ipynb
│   └── 05_advanced_analytics.ipynb
├── reports/
│   ├── amfi_validation_report.md
│   ├── data_dictionary.md
│   ├── fund_master_summary.md
│   ├── fund_scorecard.csv
│   ├── hhi_report.csv
│   ├── var_cvar_report.csv
│   ├── Final_Report.pdf
│   ├── day7_final_project_report.md
│   ├── day7_presentation_12_slides.md
│   ├── final_submission_checklist.md
│   └── github_repository_structure.md
├── scripts/
│   ├── amfi_validation.py
│   ├── check_db.py
│   ├── check_scheme_performance.py
│   ├── clean_investor_transactions.py
│   ├── clean_remaining_files.py
│   ├── data_cleaning.py
│   ├── data_ingestion.py
│   ├── etl_pipeline.py
│   ├── fund_master_exploration.py
│   ├── live_nav_fetch.py
│   ├── recommender.py
│   └── run_quires.py
└── sql/
    ├── queries.sql
    └── schema.sql
```

## Notes

- The repository is organized around a full analytics workflow from ingestion to reporting.
- The `reports/` folder contains both source documentation and final output artifacts.
- The `dashboard/` folder stores the Power BI deliverable used for stakeholder presentation.
- The `data/raw/` and `data/processed/` folders separate source data from cleaned analytical outputs.
