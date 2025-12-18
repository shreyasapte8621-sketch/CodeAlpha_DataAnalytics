import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Load Dataset (from Task 1)
# -----------------------------
csv_path = "../Task 1 Web Scraping/top_movies_all_time_final.csv"
df = pd.read_csv(csv_path)

# -----------------------------
# Data Cleaning (FINAL & SAFE)
# -----------------------------

# Convert Worldwide Gross to numeric
df["Worldwide Gross Clean"] = (
    df["Worldwide Gross"]
    .astype(str)
    .str.replace(r"[^\d]", "", regex=True)
)

df["Worldwide Gross Clean"] = pd.to_numeric(
    df["Worldwide Gross Clean"], errors="coerce"
)

# Convert Release Year to numeric
df["Release Year Clean"] = pd.to_numeric(
    df["Release Year"], errors="coerce"
)

# Drop invalid rows
df.dropna(
    subset=["Worldwide Gross Clean", "Release Year Clean"],
    inplace=True
)

df["Release Year Clean"] = df["Release Year Clean"].astype(int)

# -----------------------------
# Revenue Sanity Filter
# (Keep realistic movie revenues)
# -----------------------------
df = df[
    (df["Worldwide Gross Clean"] >= 500_000_000) &
    (df["Worldwide Gross Clean"] <= 5_000_000_000)
]

print("Movies available for visualization:", len(df))

# -----------------------------
# Visualization Settings
# -----------------------------
sns.set_theme(style="whitegrid", font_scale=1.15)

# =========================================================
# GRAPH 1: Top 10 Highest Grossing Movies (BEST GRAPH)
# =========================================================
top_10 = df.sort_values(
    by="Worldwide Gross Clean",
    ascending=False
).head(10)

plt.figure(figsize=(12, 7))
sns.barplot(
    data=top_10,
    x=top_10["Worldwide Gross Clean"] / 1e9,
    y="Movie Title",
    palette="viridis"
)

plt.title(
    "Top 10 Highest Grossing Movies of All Time",
    fontsize=16,
    weight="bold"
)
plt.xlabel("Worldwide Gross (Billion USD)")
plt.ylabel("Movie Title")
plt.tight_layout()
plt.show()

# =========================================================
# GRAPH 2: Movies by Decade (BEST GRAPH)
# =========================================================
df["Decade"] = (df["Release Year Clean"] // 10) * 10

movies_by_decade = (
    df.groupby("Decade")
      .size()
      .reset_index(name="Number of Movies")
      .sort_values("Decade")
)

plt.figure(figsize=(10, 6))
sns.barplot(
    data=movies_by_decade,
    x="Decade",
    y="Number of Movies",
    palette="crest"
)

plt.title(
    "Number of Highest-Grossing Movies by Decade",
    fontsize=16,
    weight="bold"
)
plt.xlabel("Decade")
plt.ylabel("Number of Movies")
plt.tight_layout()
plt.show()

# =========================================================
# GRAPH 3: Worldwide Gross vs Release Year
# =========================================================
plt.figure(figsize=(12, 6))
sns.scatterplot(
    data=df,
    x="Release Year Clean",
    y=df["Worldwide Gross Clean"] / 1e9,
    size=df["Worldwide Gross Clean"],
    sizes=(60, 400),
    alpha=0.7,
    color="darkred"
)

plt.title(
    "Worldwide Gross vs Release Year",
    fontsize=16,
    weight="bold"
)
plt.xlabel("Release Year")
plt.ylabel("Worldwide Gross (Billion USD)")
plt.tight_layout()
plt.show()

print("\nTask 3 Visualization Completed Successfully")
