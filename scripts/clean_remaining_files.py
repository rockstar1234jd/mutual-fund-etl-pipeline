"""
clean_remaining_files.py
------------------------
Applies basic cleaning to all raw CSV files that have not already been
processed by dedicated cleaning scripts.

Skipped files (cleaned by other scripts):
  - 02_nav_history.csv
  - 07_scheme_performance.csv
  - 08_investor_transactions.csv

Operations performed for each remaining file:
  - Remove duplicate rows.
  - Drop rows where all values are missing (empty rows).
  - Save the cleaned file to data/processed/ with a '_cleaned' suffix.

Usage:
    python scripts/clean_remaining_files.py

Output:
    Cleaned CSV files in data/processed/.
"""

import pandas as pd
from pathlib import Path


# Files already handled by dedicated cleaning scripts
ALREADY_CLEANED = {
    "02_nav_history.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
}


def clean_remaining_files(
    raw_path: str = "data/raw",
    processed_path: str = "data/processed",
) -> None:
    """
    Iterate over all raw CSV files not in the exclusion set, apply basic
    cleaning, and save results to the processed folder.

    Parameters
    ----------
    raw_path : str
        Path to the directory containing raw CSV files.
    processed_path : str
        Path to the directory where cleaned files will be saved.
    """
    raw_dir = Path(raw_path)
    processed_dir = Path(processed_path)
    processed_dir.mkdir(parents=True, exist_ok=True)

    for file in sorted(raw_dir.glob("*.csv")):
        if file.name in ALREADY_CLEANED:
            continue

        df = pd.read_csv(file)

        before = len(df)
        df = df.drop_duplicates()
        df = df.dropna(how="all")
        after = len(df)

        output_file = processed_dir / f"{file.stem}_cleaned.csv"
        df.to_csv(output_file, index=False)

        print(f"Cleaned: {file.name} | Rows: {before} → {after} | Saved: {output_file.name}")

    print("\nAll remaining files cleaned successfully.")


if __name__ == "__main__":
    clean_remaining_files()
