"""
etl_pipeline.py
---------------
ETL pipeline that loads all cleaned CSV files from data/processed/ into the
SQLite database at data/db/bluestock_mf.db.

Each CSV file is loaded into a table named after the file stem with the
'_cleaned' suffix removed (e.g., '01_fund_master_cleaned.csv' → table
'01_fund_master').  Existing tables are replaced on each run to ensure
the database reflects the latest processed data.

Usage:
    python scripts/etl_pipeline.py

Output:
    Populated SQLite database at data/db/bluestock_mf.db
"""

import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path


DB_PATH = "data/db/bluestock_mf.db"
PROCESSED_FOLDER = Path("data/processed")


def load_processed_to_db(
    db_path: str = DB_PATH,
    processed_folder: Path = PROCESSED_FOLDER,
) -> None:
    """
    Load all cleaned CSV files from the processed folder into the SQLite
    database, replacing existing tables.

    Parameters
    ----------
    db_path : str
        Path to the SQLite database file.
    processed_folder : Path
        Path to the directory containing cleaned CSV files.
    """
    engine = create_engine(f"sqlite:///{db_path}")
    loaded = 0

    for file in sorted(processed_folder.glob("*.csv")):
        table_name = file.stem.replace("_cleaned", "")

        df = pd.read_csv(file)
        df.to_sql(table_name, engine, if_exists="replace", index=False)

        print(f"Loaded table: {table_name:40s} ({len(df):,} rows)")
        loaded += 1

    print(f"\nDatabase creation completed. {loaded} table(s) loaded into {db_path}")


if __name__ == "__main__":
    load_processed_to_db()
