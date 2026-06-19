"""
live_nav_fetch.py
-----------------
Fetches live NAV data for six large-cap bluechip funds from the MFAPI
public API (https://api.mfapi.in) and saves the results as CSV files
in data/raw/.

Funds fetched:
  - HDFC Top 100          (AMFI: 125497)
  - SBI Bluechip          (AMFI: 119551)
  - ICICI Bluechip        (AMFI: 120503)
  - Nippon Large Cap      (AMFI: 118632)
  - Axis Bluechip         (AMFI: 119092)
  - Kotak Bluechip        (AMFI: 120841)

Usage:
    python scripts/live_nav_fetch.py

Output:
    CSV files saved to data/raw/ (e.g., hdfc_top_100_nav.csv)
"""

import os
import requests
import pandas as pd


FUNDS = {
    "hdfc_top_100": 125497,
    "sbi_bluechip": 119551,
    "icici_bluechip": 120503,
    "nippon_large_cap": 118632,
    "axis_bluechip": 119092,
    "kotak_bluechip": 120841,
}

OUTPUT_FOLDER = "data/raw"
BASE_URL = "https://api.mfapi.in/mf/{scheme_code}"


def fetch_live_nav(
    funds: dict = FUNDS,
    output_folder: str = OUTPUT_FOLDER,
) -> None:
    """
    Fetch NAV history for each fund from MFAPI and save to CSV.

    Parameters
    ----------
    funds : dict
        Mapping of fund name (used as filename prefix) to AMFI scheme code.
    output_folder : str
        Directory where the CSV files will be saved.
    """
    os.makedirs(output_folder, exist_ok=True)

    for fund_name, scheme_code in funds.items():
        url = BASE_URL.format(scheme_code=scheme_code)

        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()

            data = response.json()
            nav_df = pd.DataFrame(data["data"])

            filename = f"{fund_name}_nav.csv"
            filepath = os.path.join(output_folder, filename)
            nav_df.to_csv(filepath, index=False)

            print(f"Saved: {filename} ({len(nav_df):,} rows)")

        except requests.RequestException as exc:
            print(f"Error fetching {fund_name} (AMFI {scheme_code}): {exc}")


if __name__ == "__main__":
    fetch_live_nav()
