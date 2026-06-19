"""
fund_master_exploration.py
--------------------------
Prints a descriptive summary of the fund master dataset including scheme
count, fund house distribution, categories, sub-categories, and risk grades.

Usage:
    python scripts/fund_master_exploration.py

Output:
    Console summary of fund master characteristics.
"""

import pandas as pd


def explore_fund_master(input_path: str = "data/raw/01_fund_master.csv") -> None:
    """
    Load the fund master dataset and print descriptive summary statistics.

    Parameters
    ----------
    input_path : str
        Path to the raw fund master CSV file.
    """
    df = pd.read_csv(input_path)

    print("=" * 50)
    print("FUND MASTER SUMMARY")
    print("=" * 50)
    print(f"Total Schemes      : {len(df)}")
    print(f"Unique Fund Houses : {df['fund_house'].nunique()}")

    print("\nTop Fund Houses by Scheme Count:")
    print(df["fund_house"].value_counts().head(10).to_string())

    print("\nCategories:")
    print(df["category"].value_counts().to_string())

    print("\nTop 20 Sub-Categories:")
    print(df["sub_category"].value_counts().head(20).to_string())

    print("\nRisk Categories:")
    print(df["risk_category"].value_counts().to_string())


if __name__ == "__main__":
    explore_fund_master()
