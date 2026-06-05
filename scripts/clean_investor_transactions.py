import pandas as pd

# Load data
df = pd.read_csv("data/raw/08_investor_transactions.csv")

# Convert date column
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Remove duplicates
df = df.drop_duplicates()

# Keep only positive transaction amounts
df = df[df["amount_inr"] > 0]

# Standardize transaction types
df["transaction_type"] = (
    df["transaction_type"]
    .str.strip()
    .str.title()
)

valid_types = ["Sip", "Lumpsum", "Redemption"]
df = df[df["transaction_type"].isin(valid_types)]

# Standardize KYC status
df["kyc_status"] = (
    df["kyc_status"]
    .str.strip()
    .str.title()
)

# Check valid KYC values
print("\nKYC Status Values:")
print(df["kyc_status"].value_counts())

# Save cleaned file
df.to_csv(
    "data/processed/08_investor_transactions_cleaned.csv",
    index=False
)

print("\nCleaning completed successfully!")
print("Final Shape:", df.shape)
