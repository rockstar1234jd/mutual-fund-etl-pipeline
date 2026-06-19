"""
clean_investor_transactions.py
-------------------------------
Cleans the investor transactions dataset (08_investor_transactions.csv).

Operations performed:
  - Parse 'transaction_date' as datetime.
  - Remove duplicate rows.
  - Keep only rows with positive transaction amounts.
  - Standardize 'transaction_type' values (title case).
  - Filter to valid transaction types: Sip, Lumpsum, Redemption.
  - Standardize 'kyc_status' values (title case).
  - Save the cleaned file to data/processed/.

Usage:
    python scripts/clean_investor_transactions.py

Output:
    data/processed/08_investor_transactions_cleaned.csv
"""

import pandas as pd


VALID_TRANSACTION_TYPES = {"Sip", "Lumpsum", "Redemption"}


def clean_investor_transactions(
    input_path: str = "data/raw/08_investor_transactions.csv",
    output_path: str = "data/processed/08_investor_transactions_cleaned.csv",
) -> pd.DataFrame:
    """
    Load, clean, and save the investor transactions dataset.

    Parameters
    ----------
    input_path : str
        Path to the raw investor transactions CSV file.
    output_path : str
        Destination path for the cleaned CSV file.

    Returns
    -------
    pd.DataFrame
        Cleaned investor transactions dataframe.
    """
    df = pd.read_csv(input_path)

    # Parse date column
    df["transaction_date"] = pd.to_datetime(df["transaction_date"])

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Keep only positive transaction amounts
    df = df[df["amount_inr"] > 0]

    # Standardize transaction type labels
    df["transaction_type"] = df["transaction_type"].str.strip().str.title()
    df = df[df["transaction_type"].isin(VALID_TRANSACTION_TYPES)]

    # Standardize KYC status labels
    df["kyc_status"] = df["kyc_status"].str.strip().str.title()

    df.to_csv(output_path, index=False)

    print(f"Cleaning completed. Saved to {output_path}")
    print(f"Final shape: {df.shape}")
    print("\nKYC Status Distribution:")
    print(df["kyc_status"].value_counts())

    return df


if __name__ == "__main__":
    clean_investor_transactions()
