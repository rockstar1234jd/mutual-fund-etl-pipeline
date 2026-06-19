"""
amfi_validation.py
------------------
Validates that all AMFI scheme codes present in the fund master dataset
also have corresponding records in the NAV history dataset.

Usage:
    python scripts/amfi_validation.py

Output:
    Console summary of matched and missing codes.
    reports/amfi_validation_report.md
"""

import pandas as pd
from pathlib import Path


REPORT_PATH = Path("reports/amfi_validation_report.md")


def validate_amfi_codes(
    fund_master_path: str = "data/raw/01_fund_master.csv",
    nav_history_path: str = "data/raw/02_nav_history.csv",
) -> dict:
    """
    Compare AMFI codes between the fund master and NAV history datasets
    and report any missing codes.

    Parameters
    ----------
    fund_master_path : str
        Path to the raw fund master CSV file.
    nav_history_path : str
        Path to the raw NAV history CSV file.

    Returns
    -------
    dict
        Dictionary with counts for total, matched, and missing codes.
    """
    fund_master = pd.read_csv(fund_master_path)
    nav_history = pd.read_csv(nav_history_path)

    fund_codes = set(fund_master["amfi_code"].unique())
    nav_codes = set(nav_history["amfi_code"].unique())

    matched_codes = fund_codes.intersection(nav_codes)
    missing_codes = fund_codes - nav_codes

    result = {
        "total_fund_codes": len(fund_codes),
        "total_nav_codes": len(nav_codes),
        "matched": len(matched_codes),
        "missing": len(missing_codes),
        "missing_codes": sorted(missing_codes),
    }

    print("Total Fund Master Codes:", result["total_fund_codes"])
    print("Total NAV History Codes:", result["total_nav_codes"])
    print("Matched Codes          :", result["matched"])
    print("Missing Codes          :", result["missing"])

    if missing_codes:
        print("\nMissing AMFI Codes:")
        print(sorted(missing_codes))
    else:
        print("\nAll AMFI codes are present in NAV history.")

    _write_report(result)
    return result


def _write_report(result: dict) -> None:
    """
    Write the validation summary to a markdown report file.

    Parameters
    ----------
    result : dict
        Validation result dictionary returned by validate_amfi_codes.
    """
    lines = [
        "# AMFI Code Validation Report\n",
        "## Validation Summary\n",
        f"- Total Fund Master Codes: {result['total_fund_codes']}",
        f"- Total NAV History Codes: {result['total_nav_codes']}",
        f"- Matched Codes: {result['matched']}",
        f"- Missing Codes: {result['missing']}\n",
        "## Result\n",
        "All scheme codes from the fund master dataset were compared "
        "against the NAV history dataset.\n",
    ]

    if result["missing"] == 0:
        lines.append("## Conclusion\n")
        lines.append(
            "Validation passed. All AMFI codes in the fund master have "
            "corresponding NAV history records."
        )
    else:
        lines.append("## Missing Codes\n")
        lines.append(", ".join(str(c) for c in result["missing_codes"]))
        lines.append("\n\n## Conclusion\n")
        lines.append(
            "Some AMFI codes are missing from NAV history. "
            "These should be investigated before further analysis."
        )

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nValidation report saved to {REPORT_PATH}")


if __name__ == "__main__":
    validate_amfi_codes()
