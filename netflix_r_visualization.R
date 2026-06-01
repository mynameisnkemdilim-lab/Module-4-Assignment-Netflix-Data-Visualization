# ============================================================
#  Netflix Shows & Movies: R Visualisation
#  Reproduces the Ratings Distribution chart using ggplot2
# ============================================================
#  Requirements:
#    install.packages(c("ggplot2", "dplyr", "readr", "scales"))
# ============================================================

library(ggplot2)
library(dplyr)
library(readr)
library(scales)

# ── 1. Load data 
df <- read_csv("Netflix_shows_movies.csv", show_col_types = FALSE)
cat("Loaded:", nrow(df), "rows x", ncol(df), "columns\n")

# ── 2. Clean: fill missing ratings with mode 
mode_rating <- names(sort(table(df$rating), decreasing = TRUE))[1]
df$rating[is.na(df$rating)] <- mode_rating
cat("Missing ratings filled with mode:", mode_rating, "\n")

# ── 3. Summarise ratings 
rating_counts <- df %>%
  count(rating, name = "n") %>%
  arrange(desc(n)) %>%
  mutate(rating = factor(rating, levels = rating))   # preserve order

# ── 4. Plot: Ratings Distribution 
p <- ggplot(rating_counts, aes(x = rating, y = n, fill = rating)) +
  geom_col(colour = "black", linewidth = 0.3, show.legend = FALSE) +
  geom_text(aes(label = comma(n)), vjust = -0.5, size = 3.2, colour = "#333333") +
  scale_fill_manual(values = colorRampPalette(c("#E50914", "#B20710", "#FFB3B3"))(nrow(rating_counts))) +
  scale_y_continuous(labels = comma, expand = expansion(mult = c(0, 0.1))) +
  labs(
    title    = "Distribution of Content Ratings on Netflix",
    subtitle = "Source: Netflix Shows & Movies dataset",
    x        = "Rating",
    y        = "Number of Titles"
  ) +
  theme_minimal(base_size = 13) +
  theme(
    plot.title      = element_text(face = "bold", size = 16, hjust = 0.5),
    plot.subtitle   = element_text(size = 10, hjust = 0.5, colour = "grey50"),
    axis.text.x     = element_text(angle = 30, hjust = 1),
    panel.grid.major.x = element_blank()
  )

# ── 5. Save 
ggsave("plots/fig_r_ratings_distribution.png", plot = p,
       width = 12, height = 6, dpi = 150)

cat("Saved → plots/fig_r_ratings_distribution.png\n")

# ── 6. Bonus: Top Genres bar chart 
genres_raw <- unlist(strsplit(na.omit(df$listed_in), ",\\s*"))
genre_df   <- data.frame(genre = trimws(genres_raw)) %>%
  count(genre, name = "n") %>%
  arrange(desc(n)) %>%
  slice_head(n = 15) %>%
  mutate(genre = factor(genre, levels = rev(genre)))

p2 <- ggplot(genre_df, aes(x = n, y = genre, fill = n)) +
  geom_col(colour = "black", linewidth = 0.3, show.legend = FALSE) +
  geom_text(aes(label = comma(n)), hjust = -0.15, size = 3.2, colour = "#333") +
  scale_fill_gradient(low = "#FF8E53", high = "#E50914") +
  scale_x_continuous(labels = comma, expand = expansion(mult = c(0, 0.12))) +
  labs(
    title    = "Top 15 Most-Watched Genres on Netflix",
    subtitle = "Source: Netflix Shows & Movies dataset",
    x        = "Number of Titles",
    y        = NULL
  ) +
  theme_minimal(base_size = 13) +
  theme(
    plot.title    = element_text(face = "bold", size = 16, hjust = 0.5),
    plot.subtitle = element_text(size = 10, hjust = 0.5, colour = "grey50"),
    panel.grid.major.y = element_blank()
  )

ggsave("plots/fig_r_top_genres.png", plot = p2,
       width = 12, height = 7, dpi = 150)

cat("Saved → plots/fig_r_top_genres.png\n")
cat("\n✅  R visualisations complete!\n")
