"""
run_pipeline.py
---------------
Master execution script for the Mutual Fund Analytics Platform.

Running this script executes the full end-to-end pipeline in the correct
order:

  Step 1 — Data Ingestion      : Profile all raw CSV files.
  Step 2 — Data Cleaning       : Clean NAV history, investor transactions,
                                  scheme performance, and remaining files.
  Step 3 — AMFI Validation     : Validate AMFI code consistency across datasets.
  Step 4 — ETL / Database Load : Load all cleaned CSVs into SQLite.
  Step 5 — Database Check      : Verify table counts in the database.
  Step 6 — SQL Queries         : Run analytical SQL queries.

Prerequisites:
  - Raw CSV files must be present in data/raw/.
  - Python dependencies must be installed (see requirements.txt).

Usage (from project root):
    python scripts/run_pipeline.py

Output:
    Cleaned files in data/processed/
    Populated SQLite database at data/db/bluestock_mf.db
    Analytical query results printed to console
    Validation report at reports/amfi_validation_report.md
"""

import sys
import time
from pathlib import Path

# Ensure the project root is on the Python path when running from scripts/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.data_ingestion import profile_raw_files
from scripts.data_cleaning import clean_nav_history
from scripts.clean_investor_transactions import clean_investor_transactions
from scripts.check_scheme_performance import clean_scheme_performance
from scripts.clean_remaining_files import clean_remaining_files
from scripts.amfi_validation import validate_amfi_codes
from scripts.etl_pipeline import load_processed_to_db
from scripts.check_db import check_database
from scripts.run_quires import run_queries


def _banner(step: int, title: str) -> None:
    """Print a formatted step banner to the console."""
    print(f"\n{'#' * 65}")
    print(f"#  STEP {step}: {title}")
    print(f"{'#' * 65}\n")


def main() -> None:
    """
    Execute the full Mutual Fund Analytics pipeline from data ingestion
    through SQL query reporting.
    """
    start = time.time()

    _banner(1, "DATA INGESTION — Raw File Profiling")
    profile_raw_files()

    _banner(2, "DATA CLEANING")
    print("--- Cleaning NAV History ---")
    clean_nav_history()

    print("\n--- Cleaning Investor Transactions ---")
    clean_investor_transactions()

    print("\n--- Cleaning Scheme Performance ---")
    clean_scheme_performance()

    print("\n--- Cleaning Remaining Files ---")
    clean_remaining_files()

    _banner(3, "AMFI CODE VALIDATION")
    validate_amfi_codes()

    _banner(4, "ETL — Loading Data into SQLite")
    load_processed_to_db()

    _banner(5, "DATABASE INTEGRITY CHECK")
    check_database()

    _banner(6, "ANALYTICAL SQL QUERIES")
    run_queries()

    elapsed = time.time() - start
    print(f"\n{'=' * 65}")
    print(f"  Pipeline completed successfully in {elapsed:.1f} seconds.")
    print(f"{'=' * 65}\n")


if __name__ == "__main__":
    main()
