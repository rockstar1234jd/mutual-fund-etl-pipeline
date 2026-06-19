"""
data_cleaning.py
----------------
Cleans the NAV history dataset (02_nav_history.csv).

Operations performed:
  - Parse 'date' column as datetime.
  - Sort records by amfi_code and date.
  - Remove duplicate rows.
  - Drop rows where NAV is zero or negative.
  - Save the cleaned file to data/processed/.

Usage:
    python scripts/data_cleaning.py

Output:
    data/processed/02_nav_history_cleaned.csv
"""

import pandas as pd


def clean_nav_history(
    input_path: str = "data/raw/02_nav_history.csv",
    output_path: str = "data/processed/02_nav_history_cleaned.csv",
) -> pd.DataFrame:
    """
    Load, clean, and save the NAV history dataset.

    Parameters
    ----------
    input_path : str
        Path to the raw NAV history CSV file.
    output_path : str
        Destination path for the cleaned CSV file.

    Returns
    -------
    pd.DataFrame
        Cleaned NAV history dataframe.
    """
    df = pd.read_csv(input_path)

    # Parse date column
    df["date"] = pd.to_datetime(df["date"])

    # Sort by fund and date for consistent ordering
    df = df.sort_values(["amfi_code", "date"])

    # Remove exact duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    print(f"Duplicates removed: {before - len(df)}")

    # Keep only records with valid positive NAV
    df = df[df["nav"] > 0]

    df.to_csv(output_path, index=False)
    print(f"Cleaning completed. Saved to {output_path}")
    print(f"Final shape: {df.shape}")

    return df


if __name__ == "__main__":
    clean_nav_history()
