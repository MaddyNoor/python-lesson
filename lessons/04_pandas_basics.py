"""Pandas basics: DataFrame, read_csv, filtering, groupby, and cleaning.

Install in the project venv (VS Code PowerShell terminal):
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

Run:
    python lessons/04_pandas_basics.py

Sample data lives in data/pandas_students.csv. If missing, this lesson
creates it without overwriting an existing file.
"""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = PROJECT_ROOT / "data" / "pandas_students.csv"


def make_sample_csv_if_needed():
    """Practice data banayein; existing CSV ko overwrite nahi karte."""
    CSV_FILE.parent.mkdir(exist_ok=True)
    if CSV_FILE.exists():
        return

    sample_csv = """name,city,course,score
Ali,Lahore,Python,88
Sara,Karachi,Python,95
Ahmed,Lahore,Data,72
Zoya,Islamabad,Data,85
Ali,Lahore,Python,88
Bilal,Karachi,Python,
Hina,,Data,90
"""
    CSV_FILE.write_text(sample_csv, encoding="utf-8")


def main():
    make_sample_csv_if_needed()

    # read_csv CSV file ko parh kar DataFrame banata hai.
    df = pd.read_csv(CSV_FILE)

    print("=== DataFrame ===")
    print(df)
    print("\nRows aur columns:", df.shape)
    print("Column names:", list(df.columns))
    print("\nData types:")
    print(df.dtypes)

    # Filtering: condition ke mutabiq rows select karna.
    print("\n=== Filtering ===")
    high_scores = df[df["score"] >= 85]
    print("Score 85 ya us se zyada:")
    print(high_scores)

    python_students = df[df["course"] == "Python"]
    print("\nSirf Python course:")
    print(python_students)

    # groupby ke baad mean har course ka average score nikalta hai.
    print("\n=== Groupby ===")
    average_by_course = df.groupby("course")["score"].mean()
    print("Har course ka average score:")
    print(average_by_course)

    # Cleaning: missing values ko dhoondhna.
    print("\n=== Cleaning: null values ===")
    print("Har column mein missing values:")
    print(df.isna().sum())

    cleaned = df.copy()  # Original df ko rakh kar copy clean karte hain.
    cleaned["city"] = cleaned["city"].fillna("Unknown")
    # Score numeric hai; missing score ko score ke average se fill karte hain.
    cleaned["score"] = cleaned["score"].fillna(cleaned["score"].mean())
    print("\nNulls fill karne ke baad:")
    print(cleaned)

    # Duplicate row check aur removal.
    print("\n=== Cleaning: duplicates ===")
    print("Duplicate rows:", int(cleaned.duplicated().sum()))
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)
    print("Duplicates remove karne ke baad:")
    print(cleaned)

    print("\nNote: cleaning sirf memory mein hui hai; original CSV change nahi hui.")


if __name__ == "__main__":
    main()
