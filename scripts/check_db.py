"""
check_db.py
-----------
Verifies the SQLite database by listing all tables and printing row counts
for each one.  Use this script to confirm that the ETL pipeline loaded data
correctly.

Usage:
    python scripts/check_db.py

Output:
    Console table showing each table name and its row count.
"""

import sqlite3


DB_PATH = "data/db/bluestock_mf.db"


def check_database(db_path: str = DB_PATH) -> None:
    """
    Connect to the SQLite database, list all tables, and print row counts.

    Parameters
    ----------
    db_path : str
        Path to the SQLite database file.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
    tables = [row[0] for row in cursor.fetchall()]

    print(f"Database: {db_path}")
    print(f"Total tables: {len(tables)}\n")
    print(f"{'Table Name':<45} {'Row Count':>10}")
    print("-" * 57)

    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM '{table}'")
        count = cursor.fetchone()[0]
        print(f"{table:<45} {count:>10,}")

    conn.close()
    print("\nDatabase check completed.")


if __name__ == "__main__":
    check_database()
