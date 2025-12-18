import requests
import pandas as pd
from io import StringIO

URL = "https://en.wikipedia.org/wiki/List_of_highest-grossing_films"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

print("Starting Movie Scraper (Requests + pandas.read_html)...")

# Fetch page using requests (avoids 403)
response = requests.get(URL, headers=HEADERS)
print("Status Code:", response.status_code)

if response.status_code != 200:
    raise Exception("Failed to fetch Wikipedia page")

html_content = response.text

# Read tables from HTML content (future-safe)
tables = pd.read_html(StringIO(html_content))

# First table contains highest-grossing films
df = tables[0]

print("\nRaw table loaded successfully")
print(df.head())

# -----------------------------
# CORRECT COLUMN MAPPING
# -----------------------------
# Actual columns: Rank | Peak | Title | Worldwide gross | Year | Ref

df = df.rename(columns={
    "Title": "Movie Title",
    "Worldwide gross": "Worldwide Gross",
    "Year": "Release Year"
})

# Keep only required columns
df = df[["Rank", "Movie Title", "Release Year", "Worldwide Gross"]]

# -----------------------------
# Data Cleaning
# -----------------------------

# Clean Release Year (ensure 4-digit year)
df["Release Year"] = (
    df["Release Year"]
    .astype(str)
    .str.extract(r"(19\d{2}|20\d{2})")[0]
)

# Clean Worldwide Gross (remove currency symbols, commas)
df["Worldwide Gross"] = (
    df["Worldwide Gross"]
    .astype(str)
    .str.replace(r"[^\d]", "", regex=True)
)

# Drop invalid rows
df.dropna(subset=["Release Year", "Worldwide Gross"], inplace=True)

# Reset index
df.reset_index(drop=True, inplace=True)

# Save CSV
df.to_csv("top_movies_all_time_final.csv", index=False)

print("\nScraping completed successfully!")
print("Movies scraped:", len(df))
print(df.head())
