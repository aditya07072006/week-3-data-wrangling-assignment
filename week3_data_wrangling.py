"""Week 3 assignment: clean a messy dataset using Python and Pandas.

Run from this folder with: python week3_data_wrangling.py
Input: data.csv
Outputs: cleaned_data.csv and filtered_data.csv
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data.csv"
CLEANED_FILE = BASE_DIR / "cleaned_data.csv"
FILTERED_FILE = BASE_DIR / "filtered_data.csv"


def load_data(file_path: Path) -> pd.DataFrame:
    """Load the supplied CSV file."""
    return pd.read_csv(file_path)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean missing values, inconsistent dates, and duplicate records."""
    data = df.copy()

    # Remove duplicate rows so the same workout is not counted twice.
    data = data.drop_duplicates()

    # Remove surrounding single/double quotes from date values.
    date_text = data["Date"].astype("string").str.strip().str.strip("'").str.strip('"')
    # The source has both YYYY/MM/DD and one YYYYMMDD date value.
    date_text = date_text.str.replace(r"^(\d{4})(\d{2})(\d{2})$", r"\1-\2-\3", regex=True)
    data["Date"] = pd.to_datetime(date_text, errors="coerce")

    # A row without a date cannot be assigned to a day, so remove that row.
    data = data.dropna(subset=["Date"])

    # Fill missing Calories with the median of the available values.
    data["Calories"] = data["Calories"].fillna(data["Calories"].median())

    # Add useful derived columns.
    data["Calories_per_Minute"] = (data["Calories"] / data["Duration"]).round(2)
    data["Pulse_Category"] = data["Pulse"].apply(
        lambda pulse: "High" if pulse >= 120 else "Normal"
    )

    return data.sort_values("Date").reset_index(drop=True)


def main() -> None:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {INPUT_FILE.name}. Keep this script in the same folder as data.csv."
        )

    original = load_data(INPUT_FILE)
    cleaned = clean_data(original)

    # Filter records for sessions lasting at least 45 minutes with pulse >= 100.
    filtered = cleaned.loc[
        (cleaned["Duration"] >= 45) & (cleaned["Pulse"] >= 100)
    ].copy()

    cleaned.to_csv(CLEANED_FILE, index=False, date_format="%Y-%m-%d")
    filtered.to_csv(FILTERED_FILE, index=False, date_format="%Y-%m-%d")

    print("WEEK 3 - PYTHON & DATA WRANGLING")
    print("=" * 40)
    print(f"Original rows: {len(original)}")
    print(f"Rows after cleaning: {len(cleaned)}")
    print(f"Rows after filtering: {len(filtered)}")
    print("\nMissing values after cleaning:")
    print(cleaned.isna().sum())
    print("\nCleaned data preview:")
    print(cleaned.head())
    print(f"\nSaved: {CLEANED_FILE.name} and {FILTERED_FILE.name}")


if __name__ == "__main__":
    main()
