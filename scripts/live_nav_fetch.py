import requests
import pandas as pd
import os

funds = {
    "hdfc_top_100": 125497,
    "sbi_bluechip": 119551,
    "icici_bluechip": 120503,
    "nippon_large_cap": 118632,
    "axis_bluechip": 119092,
    "kotak_bluechip": 120841
}

output_folder = "data/raw"

for fund_name, scheme_code in funds.items():
    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        nav_df = pd.DataFrame(data["data"])

        filename = f"{fund_name}_nav.csv"
        nav_df.to_csv(
            os.path.join(output_folder, filename),
            index=False
        )

        print(f"Saved: {filename}")

    except Exception as e:
        print(f"Error fetching {fund_name}: {e}")