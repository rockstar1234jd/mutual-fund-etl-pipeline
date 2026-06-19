"""
run_queries.py
--------------
Executes a set of predefined analytical SQL queries against the SQLite
database and prints the results to the console.

Queries included:
  1. Average transaction amount by transaction type.
  2. Top 10 fund houses by total AUM.
  3. Monthly SIP inflow trend.
  4. Fund count by risk category.

Usage:
    python scripts/run_queries.py

Output:
    Query results printed to console.
"""

import sqlite3
import pandas as pd


DB_PATH = "data/db/bluestock_mf.db"

QUERIES = {
    "Average Transaction Amount by Type": """
        SELECT
            transaction_type,
            ROUND(AVG(amount_inr), 2)  AS avg_amount_inr,
            COUNT(*)                   AS transaction_count
        FROM "08_investor_transactions"
        GROUP BY transaction_type
        ORDER BY avg_amount_inr DESC;
    """,

    "Fund Count by Risk Category": """
        SELECT
            risk_category,
            COUNT(*) AS fund_count
        FROM "01_fund_master"
        GROUP BY risk_category
        ORDER BY fund_count DESC;
    """,

    "Top 10 Schemes by 3-Year Return": """
        SELECT
            scheme_name,
            fund_house,
            return_3yr_pct,
            sharpe_ratio,
            expense_ratio_pct
        FROM "07_scheme_performance"
        ORDER BY return_3yr_pct DESC
        LIMIT 10;
    """,
}


def run_queries(db_path: str = DB_PATH) -> None:
    """
    Open a connection to the SQLite database, execute each query, and
    print results to the console.

    Parameters
    ----------
    db_path : str
        Path to the SQLite database file.
    """
    conn = sqlite3.connect(db_path)

    for title, query in QUERIES.items():
        print(f"\n{'=' * 60}")
        print(f"  {title}")
        print("=" * 60)
        try:
            result = pd.read_sql_query(query, conn)
            print(result.to_string(index=False))
        except Exception as exc:
            print(f"  Query failed: {exc}")

    conn.close()
    print("\nAll queries executed.")


if __name__ == "__main__":
    run_queries()
