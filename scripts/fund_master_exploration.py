import pandas as pd

df = pd.read_csv("data/raw/01_fund_master.csv")

print("Total Schemes:", len(df))
print("Unique Fund Houses:", df["fund_house"].nunique())

print("\nFund Houses:")
print(df["fund_house"].value_counts().head(10))

print("\nCategories:")
print(df["category"].value_counts())

print("\nSub Categories:")
print(df["sub_category"].value_counts().head(20))

print("\nRisk Categories:")
print(df["risk_category"].value_counts())