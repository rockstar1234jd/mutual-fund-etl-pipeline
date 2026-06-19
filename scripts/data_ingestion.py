"""
data_ingestion.py
-----------------
Scans the data/raw directory and prints a summary profile for every CSV file.
Covers shape, data types, first 5 rows, missing values, and duplicate counts.

Usage:
    python scripts/data_ingestion.py

Output:
    Console summary for each raw CSV file found in data/raw/.
"""

import os
import pandas as pd


def profile_raw_files(raw_folder: str = "data/raw") -> None:
    """
    Iterate over all CSV files in the raw data folder and print a profile
    summary for each file.

    Parameters
    ----------
    raw_folder : str
        Relative path to the folder containing raw CSV files.
        Defaults to 'data/raw'.
    """
    for filename in sorted(os.listdir(raw_folder)):
        if not filename.endswith(".csv"):
            continue

        filepath = os.path.join(raw_folder, filename)

        try:
            df = pd.read_csv(filepath)

            print("\n" + "=" * 60)
            print(f"FILE: {filename}")
            print("=" * 60)
            print("Shape:", df.shape)
            print("\nData Types:")
            print(df.dtypes)
            print("\nFirst 5 Rows:")
            print(df.head())
            print("\nMissing Values:")
            print(df.isnull().sum())
            print("\nDuplicate Rows:", df.duplicated().sum())

        except Exception as exc:
            print(f"Error reading {filename}: {exc}")


if __name__ == "__main__":
    profile_raw_files()
