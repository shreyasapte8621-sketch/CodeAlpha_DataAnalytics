import pandas as pd
import re

# Load dataset from Task 1
csv_path = "../Task 1 Web Scraping/top_movies_all_time_final.csv"
df = pd.read_csv(csv_path)

print("\nDataset Loaded Successfully")
print("-" * 60)

# -----------------------------
# Initial Inspection
# -----------------------------

print("\nFirst 5 Records:")
print(df.head().to_string(index=False))

print("\nDataset Shape (Rows, Columns):")
print(df.shape)

print("\nDataset Info:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------
# Duplicate Check
# -----------------------------

duplicates = df.duplicated().sum()
print("\nDuplicate Rows:", duplicates)

if duplicates > 0:
    df.drop_duplicates(inplace=True)
    print("Duplicates removed.")

# -----------------------------
# Data Cleaning
# -----------------------------

def extract_numeric(value):
    digits = re.findall(r"\d+", str(value))
    return int("".join(digits)) if digits else None

df["Worldwide Gross Clean"] = df["Worldwide Gross"].apply(extract_numeric)
df["Release Year Clean"] = df["Release Year"].apply(extract_numeric)

before = len(df)
df.dropna(subset=["Worldwide Gross Clean", "Release Year Clean"], inplace=True)
after = len(df)

print(f"\nRows removed due to invalid values: {before - after}")

# -----------------------------
# Descriptive Statistics
# -----------------------------

print("\nWorldwide Gross Statistics:")
print(df["Worldwide Gross Clean"].describe())

print("\nRelease Year Statistics:")
print(df["Release Year Clean"].describe())

# -----------------------------
# Top Movies (Tabular Insight)
# -----------------------------

top_10_movies = df.sort_values(
    by="Worldwide Gross Clean",
    ascending=False
).head(10)

print("\nTop 10 Highest Grossing Movies (Table):")
print(
    top_10_movies[
        ["Rank", "Movie Title", "Release Year Clean", "Worldwide Gross"]
    ].to_string(index=False)
)

# -----------------------------
# Decade Analysis
# -----------------------------

df["Decade"] = (df["Release Year Clean"] // 10) * 10
movies_by_decade = df["Decade"].value_counts().sort_index()

print("\nMovies Count by Decade:")
print(movies_by_decade)

print("\nEDA Completed Successfully (No Visualizations)")
