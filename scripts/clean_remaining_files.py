import pandas as pd
from pathlib import Path

raw_path = Path("data/raw")
processed_path = Path("data/processed")

already_cleaned = {
    "02_nav_history.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv"
}

for file in raw_path.glob("*.csv"):

    if file.name in already_cleaned:
        continue

    df = pd.read_csv(file)

    df = df.drop_duplicates()
    df = df.dropna(how="all")

    output_file = processed_path / f"{file.stem}_cleaned.csv"

    df.to_csv(output_file, index=False)

    print(f"Cleaned: {file.name}")