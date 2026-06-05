from pathlib import Path

files = list(Path("data/processed").glob("*.csv"))

for f in files:
    print(f.name)

print("\nTotal Files:", len(files))