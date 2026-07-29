import pandas as pd

df = pd.read_csv("data/books_raw.csv")

RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

# Price arrives as text with a currency symbol, e.g "£51.77"
df["price"] = df["price"].str.replace("£", "", regex=False).astype(float)   # regex=False treats £ as a character

# Ratign is a word on the page; store it as a number so it can be aggregated
df["rating"] = df["rating"].map(RATING_MAP)

df["title"] = df["title"].str.strip()

print(df.dtypes)
print("Unmapped ratings:", df["rating"].isna().sum())
print("Categories:", df["category"].nunique())

# The catalogue lists one title twice in the same category at different prices.
# Keep lower price so that result is deterministic
before = len(df)
df = df.sort_values("price").drop_duplicates(["title", "category"], keep="first")
print(f"Dropped {before - len(df)} duplicate rows")

df.to_csv("data/books_clean.csv", index=False)
print(f"Saved {len(df)} rows")