"""
Netflix Shows & Movies: Data Analysis
=======================================
Tasks covered:
  1. Data Preparation    load & rename dataset
  2. Data Cleaning       handle missing values
  3. Data Exploration    describe / statistical analysis
  4. Data Visualisation  genres, ratings (Seaborn / Matplotlib / Pyplot)
"""

# ── Imports 
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from collections import Counter

DATA_PATH = "Netflix_shows_movies.csv"
PLOTS_DIR = "plots"

# ══════════════════════════════════════════════════════════════════════════════
# 1. DATA PREPARATION
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("1.  DATA PREPARATION")
print("=" * 60)

df = pd.read_csv(DATA_PATH)
print(f"Dataset loaded  →  {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"Columns: {df.columns.tolist()}\n")

# ══════════════════════════════════════════════════════════════════════════════
# 2. DATA CLEANING
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("2.  DATA CLEANING")
print("=" * 60)

print("\nMissing values BEFORE cleaning:")
print(df.isnull().sum().to_string())

# Fill missing values (modern pandas – no chained inplace)
df["director"]   = df["director"].fillna("Unknown")
df["cast"]       = df["cast"].fillna("Unknown")
df["country"]    = df["country"].fillna("Unknown")
df["date_added"] = df["date_added"].fillna(df["date_added"].mode()[0])
df["rating"]     = df["rating"].fillna(df["rating"].mode()[0])

# Parse dates
df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(), format="%B %d, %Y", errors="coerce"
)

print("\nMissing values AFTER cleaning:")
print(df.isnull().sum().to_string())
print(f"\nDuplicate rows: {df.duplicated().sum()}")
df = df.drop_duplicates()
print(f"Shape after deduplication: {df.shape}\n")

# ══════════════════════════════════════════════════════════════════════════════
# 3. DATA EXPLORATION
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("3.  DATA EXPLORATION")
print("=" * 60)

print("\n── dtype overview ──")
print(df.dtypes.to_string())

print("\n── describe (numeric) ──")
print(df.describe().to_string())

print("\n── describe (categorical) ──")
print(df.describe(include="str").to_string())

type_counts = df["type"].value_counts()
print(f"\nContent types:\n{type_counts.to_string()}")

print("\nTop 10 countries:")
print(df[df["country"] != "Unknown"]["country"].value_counts().head(10).to_string())

print(f"\nRelease year range : {df['release_year'].min()} – {df['release_year'].max()}")
print(f"Median release year: {df['release_year'].median()}")

# Explode multi-genre column
all_genres = []
for entry in df["listed_in"].dropna():
    all_genres.extend([g.strip() for g in entry.split(",")])
genre_counts = Counter(all_genres)
top_genres = pd.Series(genre_counts).sort_values(ascending=False).head(15)
print(f"\nTop 15 genres:\n{top_genres.to_string()}")

print(f"\nRating distribution:\n{df['rating'].value_counts().to_string()}")

df["year_added"] = df["date_added"].dt.year
print(f"\nContent added per year:\n{df['year_added'].value_counts().sort_index().to_string()}")

# ══════════════════════════════════════════════════════════════════════════════
# 4. DATA VISUALISATION
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("4.  DATA VISUALISATION")
print("=" * 60)

NETFLIX_REDS = ["#E50914","#B20710","#FF6B6B","#FF8E53","#FFC107",
                "#4CAF50","#2196F3","#9C27B0","#00BCD4","#FF5722",
                "#8A8989","#564D4D","#221F1F","#C00000","#F5F5F1"]

sns.set_theme(style="darkgrid", font="DejaVu Sans")

# ── Fig 1: Top 15 Most-Watched Genres 
fig, ax = plt.subplots(figsize=(12, 7))
bars = ax.barh(
    top_genres.index[::-1], top_genres.values[::-1],
    color=NETFLIX_REDS[:15][::-1], edgecolor="black", linewidth=0.4
)
for bar, val in zip(bars, top_genres.values[::-1]):
    ax.text(bar.get_width() + 18, bar.get_y() + bar.get_height() / 2,
            f"{val:,}", va="center", ha="left", fontsize=9, color="#333")
ax.set_xlabel("Number of Titles", fontsize=12)
ax.set_title("Top 15 Most-Watched Genres on Netflix",
             fontsize=16, fontweight="bold", pad=14)
ax.set_xlim(0, top_genres.values.max() * 1.15)
plt.tight_layout()
plt.savefig(f"{PLOTS_DIR}/fig1_top_genres.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved → plots/fig1_top_genres.png")

# ── Fig 2: Ratings Distribution 
rating_order = df["rating"].value_counts().index.tolist()
fig, ax = plt.subplots(figsize=(12, 6))
sns.countplot(
    data=df, x="rating", order=rating_order,
    hue="rating", palette="Reds_r", legend=False,
    ax=ax, edgecolor="black", linewidth=0.4
)
for p in ax.patches:
    ax.annotate(f"{int(p.get_height()):,}",
                (p.get_x() + p.get_width() / 2, p.get_height()),
                ha="center", va="bottom", fontsize=8.5, color="#333")
ax.set_title("Distribution of Content Ratings on Netflix",
             fontsize=16, fontweight="bold", pad=14)
ax.set_xlabel("Rating", fontsize=12)
ax.set_ylabel("Number of Titles", fontsize=12)
ax.tick_params(axis="x", rotation=30)
plt.tight_layout()
plt.savefig(f"{PLOTS_DIR}/fig2_ratings_distribution.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved → plots/fig2_ratings_distribution.png")

# ── Fig 3: Movies vs TV Shows (Pyplot pie) 
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(type_counts.values, labels=type_counts.index, autopct="%1.1f%%",
       colors=["#E50914", "#564D4D"], startangle=140,
       wedgeprops={"linewidth": 1.5, "edgecolor": "white"},
       textprops={"fontsize": 13})
ax.set_title("Netflix Content: Movies vs TV Shows",
             fontsize=15, fontweight="bold", pad=18)
plt.savefig(f"{PLOTS_DIR}/fig3_content_type_pie.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved → plots/fig3_content_type_pie.png")

# ── Fig 4: Top 10 Countries 
top_countries = (df[df["country"] != "Unknown"]["country"]
                 .value_counts().head(10))
fig, ax = plt.subplots(figsize=(11, 6))
sns.barplot(
    x=top_countries.values, y=top_countries.index,
    hue=top_countries.index, palette="rocket_r", legend=False,
    ax=ax, edgecolor="black", linewidth=0.4
)
for p in ax.patches:
    ax.text(p.get_width() + 5, p.get_y() + p.get_height() / 2,
            f"{int(p.get_width()):,}", va="center", fontsize=9)
ax.set_title("Top 10 Countries by Number of Netflix Titles",
             fontsize=15, fontweight="bold", pad=14)
ax.set_xlabel("Number of Titles", fontsize=12)
ax.set_ylabel("")
plt.tight_layout()
plt.savefig(f"{PLOTS_DIR}/fig4_top_countries.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved → plots/fig4_top_countries.png")

# ── Fig 5: Titles Added per Year (line plot) 
yearly = df["year_added"].value_counts().sort_index().dropna()
fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(yearly.index.astype(int), yearly.values,
        color="#E50914", linewidth=2.5, marker="o", markersize=6)
ax.fill_between(yearly.index.astype(int), yearly.values, alpha=0.15, color="#E50914")
ax.xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
ax.set_title("Netflix Titles Added per Year", fontsize=15, fontweight="bold", pad=14)
ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Number of Titles", fontsize=12)
plt.tight_layout()
plt.savefig(f"{PLOTS_DIR}/fig5_titles_per_year.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved → plots/fig5_titles_per_year.png")

# ── Fig 6: Release Year Histogram 
fig, ax = plt.subplots(figsize=(11, 5))
sns.histplot(df["release_year"], bins=40, color="#E50914",
edgecolor="black", linewidth=0.4,
kde=True, line_kws={"color": "#221F1F", "lw": 2}, ax=ax)
ax.set_title("Distribution of Release Years", fontsize=15, fontweight="bold", pad=14)
ax.set_xlabel("Release Year", fontsize=12)
ax.set_ylabel("Count", fontsize=12)
plt.tight_layout()
plt.savefig(f"{PLOTS_DIR}/fig6_release_year_hist.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved → plots/fig6_release_year_hist.png")

print("\n✅  All visualisations saved to ./plots/")
