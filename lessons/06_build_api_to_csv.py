"""BUILD: public API se data lao, Pandas se clean karo, CSV save karo.

Run from the project root after installing requirements:
    python lessons/06_build_api_to_csv.py

Internet connection zaroori hai. Output data/api_posts_clean.csv mein save hota hai.
"""

from pathlib import Path

import pandas as pd
import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"
PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_FILE = PROJECT_ROOT / "data" / "api_posts_clean.csv"


def fetch_posts():
    """Public API se JSON posts lao aur basic response checks karo."""
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()
    posts = response.json()

    if not isinstance(posts, list):
        raise ValueError("API se expected list of posts nahi mili.")
    return posts


def clean_posts(posts):
    """JSON records ko DataFrame bana kar useful columns aur clean rows rakho."""
    df = pd.DataFrame(posts)
    needed_columns = ["id", "userId", "title", "body"]

    missing_columns = [column for column in needed_columns if column not in df.columns]
    if missing_columns:
        raise ValueError(f"API response mein columns missing hain: {missing_columns}")

    # Sirf kaam ke columns rakhein aur readable column names set karein.
    df = df[needed_columns].rename(columns={"userId": "user_id"}).copy()

    # Text fields ke start/end spaces trim karo; blank text ko missing (NA) banao.
    for column in ["title", "body"]:
        df[column] = df[column].astype("string").str.strip()
        df[column] = df[column].replace("", pd.NA)

    # Id, title, ya body missing hon to record analysis ke liye kaam ka nahi.
    df = df.dropna(subset=["id", "title", "body"])

    # Same post id agar dobara aaye to pehla record rakho.
    df = df.drop_duplicates(subset="id", keep="first")
    return df.reset_index(drop=True)


def main():
    try:
        posts = fetch_posts()
        print("API se records aaye:", len(posts))

        clean_df = clean_posts(posts)
        print("Cleaning ke baad records:", len(clean_df))
        print("Pehli 5 rows:")
        print(clean_df.head())

        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
        clean_df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")
        print(f"\nClean CSV save ho gayi: {OUTPUT_FILE}")
    except requests.RequestException as error:
        print("API request fail hui. Internet ya API connection check karein:", error)
    except (ValueError, TypeError) as error:
        print("API data expected format mein nahi:", error)


if __name__ == "__main__":
    main()
