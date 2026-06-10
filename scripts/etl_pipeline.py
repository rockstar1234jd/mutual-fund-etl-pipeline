import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

db_path = "data/db/bluestock_mf.db"

engine = create_engine(f"sqlite:///{db_path}")

processed_folder = Path("data/processed")

for file in processed_folder.glob("*.csv"):

    table_name = file.stem.replace("_cleaned", "")

    df = pd.read_csv(file)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"Loaded table: {table_name}")

print("\nDatabase creation completed.")