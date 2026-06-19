"""
check_scheme_performance.py
----------------------------
Cleans and validates the scheme performance dataset (07_scheme_performance.csv).

Operations performed:
  - Remove duplicate rows.
  - Coerce all numeric metric columns to float, replacing invalid entries with NaN.
  - Identify and report expense ratio anomalies (outside the 0.1% – 2.5% range).
  - Drop rows with missing values in critical numeric columns.
  - Save the cleaned file to data/processed/.

Usage:
    python scripts/check_scheme_performance.py

Output:
    data/processed/07_scheme_performance_cleaned.csv
"""

import pandas as pd


NUMERIC_COLS = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating",
]

EXPENSE_RATIO_MIN = 0.1
EXPENSE_RATIO_MAX = 2.5


def clean_scheme_performance(
    input_path: str = "data/raw/07_scheme_performance.csv",
    output_path: str = "data/processed/07_scheme_performance_cleaned.csv",
) -> pd.DataFrame:
    """
    Load, validate, clean, and save the scheme performance dataset.

    Parameters
    ----------
    input_path : str
        Path to the raw scheme performance CSV file.
    output_path : str
        Destination path for the cleaned CSV file.

    Returns
    -------
    pd.DataFrame
        Cleaned scheme performance dataframe.
    """
    df = pd.read_csv(input_path)

    # Remove exact duplicates
    df = df.drop_duplicates()

    # Coerce numeric columns; invalid entries become NaN
    for col in NUMERIC_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Report expense ratio anomalies before dropping
    anomalies = df[
        (df["expense_ratio_pct"] < EXPENSE_RATIO_MIN)
        | (df["expense_ratio_pct"] > EXPENSE_RATIO_MAX)
    ]
    print(f"Expense Ratio Anomalies ({len(anomalies)} found):")
    if not anomalies.empty:
        print(anomalies[["scheme_name", "expense_ratio_pct"]].to_string(index=False))

    # Drop rows with missing values in critical columns
    df = df.dropna(subset=NUMERIC_COLS)

    df.to_csv(output_path, index=False)

    print(f"\nCleaning completed. Saved to {output_path}")
    print(f"Final shape: {df.shape}")

    return df


if __name__ == "__main__":
    clean_scheme_performance()
