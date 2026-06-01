# Netflix Shows & Movies: Data Analysis Project

# Overview

This project performs end-to-end analysis of the Netflix Shows & Movies
dataset covering data preparation, cleaning, exploration, and visualisation
in both **Python** and **R**.

---

# Project Structure

```
Netflix_shows_movies/
│
├── Netflix_shows_movies.csv        ← Renamed source dataset
│
├── netflix_analysis.py             ← Main Python analysis script
├── netflix_r_visualization.R       ← R visualisation script
│
├── plots/
│   ├── fig1_top_genres.png               # Top 15 genres (horizontal bar)
│   ├── fig2_ratings_distribution.png     # Ratings count plot
│   ├── fig3_content_type_pie.png         # Movies vs TV Shows (pie)
│   ├── fig4_top_countries.png            # Top 10 producing countries
│   ├── fig5_titles_per_year.png          # Titles added per year (line)
│   ├── fig6_release_year_hist.png        # Release year histogram
│   ├── fig_r_ratings_distribution.png   # R: ratings bar chart
│   └── fig_r_top_genres.png             # R: top genres bar chart
│
└── README.md                       ← This file
```

---

# Requirements

# Python
- Python 3.8+
- pandas
- numpy
- matplotlib
- seaborn

Install all dependencies:
```bash
pip install pandas numpy matplotlib seaborn
```

# R
- R 4.0+
- ggplot2
- dplyr
- readr
- scales

Install R packages:
```r
install.packages(c("ggplot2", "dplyr", "readr", "scales"))
```

---

# How to Run

# Python Analysis
```bash
cd Netflix_shows_movies
python3 netflix_analysis.py
```
This will:
1. Load and rename the dataset
2. Clean all missing values
3. Print statistical exploration to the console
4. Save 6 PNG visualisations into `plots/`

# R Visualisation
```r
# From within R or RStudio, set the working directory to Netflix_shows_movies/
setwd("/path/to/Netflix_shows_movies")
source("netflix_r_visualization.R")
```
This generates two additional plots in `plots/` using ggplot2.

---

# Tasks Completed

| Task | Description | File |
|------|-------------|------|
| Data Preparation | Load CSV, rename to `Netflix_shows_movies` | `netflix_analysis.py` §1 |
| Data Cleaning | Fill NAs: director/cast/country → "Unknown"; rating/date → mode | `netflix_analysis.py` §2 |
| Data Exploration | `.describe()`, value counts, genre explosion, year analysis | `netflix_analysis.py` §3 |
| Visualisation – Genres | Top 15 genres horizontal bar (Matplotlib) | `fig1_top_genres.png` |
| Visualisation – Ratings | Ratings distribution count plot (Seaborn) | `fig2_ratings_distribution.png` |
| Visualisation – Types | Movies vs TV Shows pie chart (Pyplot) | `fig3_content_type_pie.png` |
| Visualisation – Countries | Top 10 countries bar (Seaborn) | `fig4_top_countries.png` |
| Visualisation – Timeline | Titles added per year line plot (Matplotlib) | `fig5_titles_per_year.png` |
| Visualisation – History | Release year histogram + KDE (Seaborn) | `fig6_release_year_hist.png` |
| R Integration | Ratings distribution + genres chart (ggplot2) | `netflix_r_visualization.R` |

---

# Key Findings

- **6,234 titles** in the dataset (4,265 Movies / 1,969 TV Shows)
- **Most common rating:** TV-MA (2,037 titles — 33% of catalogue)
- **Top genre:** International Movies (1,927 titles)
- **Top country:** United States (2,032 titles), followed by India (777)
- **Content growth peaked in 2019** with 2,349 titles added that year
- **Release years span 1925–2020**, with the median at 2016

---

# Libraries Used

| Library | Purpose |
|---------|---------|
| `pandas` | Data loading, cleaning, exploration |
| `numpy` | Numerical operations |
| `matplotlib.pyplot` | Pie charts, line plots, base figure control |
| `seaborn` | Count plots, bar plots, histograms with KDE |
| `ggplot2` (R) | Grammar-of-graphics bar charts |
| `dplyr` (R) | Data wrangling |
| `readr` (R) | Fast CSV loading |
| `scales` (R) | Number formatting on axes |
