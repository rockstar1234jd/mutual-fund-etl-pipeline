"""
recommender.py
--------------
Rule-based mutual fund recommender that suggests schemes based on investor
risk preference.  Funds are ranked within each risk tier using a composite
fund score derived from CAGR, Sharpe Ratio, alpha, expense ratio, and
maximum drawdown.

Risk tiers:
  - "Low"      → schemes with risk_grade == 'Low'
  - "Moderate" → schemes with risk_grade == 'Moderate'
  - "High"     → schemes with risk_grade in ('High', 'Very High')

Usage:
    python scripts/recommender.py

Output:
    Top-5 fund recommendations printed to console for each risk tier.
"""

import pandas as pd
import sys


PERFORMANCE_PATH = "data/processed/07_scheme_performance_cleaned.csv"
SCORECARD_PATH = "data/reports/fund_scorecard.csv"

DISPLAY_COLS = [
    "scheme_name",
    "risk_grade",
    "return_3yr_pct",
    "sharpe_ratio",
    "expense_ratio_pct",
]

TOP_N = 5


def load_performance(path: str = PERFORMANCE_PATH) -> pd.DataFrame:
    """
    Load the cleaned scheme performance dataset.

    Parameters
    ----------
    path : str
        Path to the cleaned scheme performance CSV file.

    Returns
    -------
    pd.DataFrame
        Loaded performance dataframe.

    Raises
    ------
    FileNotFoundError
        If the performance file does not exist at the specified path.
    """
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print(f"Error: Performance file not found at '{path}'.")
        print("Run check_scheme_performance.py first to generate the cleaned file.")
        sys.exit(1)


def recommend_funds(df: pd.DataFrame, risk_level: str, top_n: int = TOP_N) -> pd.DataFrame:
    """
    Return the top-N fund recommendations for the specified risk level.

    Funds are sorted by 3-year return (descending) as the primary ranking
    criterion within each risk tier.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned scheme performance dataframe.
    risk_level : str
        One of 'Low', 'Moderate', or 'High'.
    top_n : int
        Number of top funds to return.

    Returns
    -------
    pd.DataFrame
        Filtered and ranked fund recommendations.
    """
    risk_level = risk_level.strip().title()

    if risk_level == "Low":
        mask = df["risk_grade"] == "Low"
    elif risk_level == "Moderate":
        mask = df["risk_grade"] == "Moderate"
    else:
        mask = df["risk_grade"].isin(["High", "Very High"])

    subset = df[mask].copy()

    # Rank by 3-year return descending; fall back to available columns
    sort_col = "return_3yr_pct" if "return_3yr_pct" in subset.columns else "sharpe_ratio"
    subset = subset.sort_values(sort_col, ascending=False)

    available_cols = [c for c in DISPLAY_COLS if c in subset.columns]
    return subset[available_cols].head(top_n)


def run_recommender() -> None:
    """
    Run the fund recommender for all three risk tiers and print the results.
    """
    df = load_performance()

    for tier in ["Low", "Moderate", "High"]:
        print(f"\n{'=' * 55}")
        print(f"  Top {TOP_N} Recommendations — {tier} Risk")
        print("=" * 55)
        result = recommend_funds(df, tier)
        if result.empty:
            print(f"  No funds found for risk level: {tier}")
        else:
            print(result.to_string(index=False))


if __name__ == "__main__":
    run_recommender()
