import pandas as pd

df = pd.read_csv("data/books_raw.csv")

print(df.shape)
print()
print(df.head())
print()
print(df.dtypes)
print()
print(df["rating"].value_counts())
print()
print(df["availability"].value_counts())
print()
print("Nulls:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())


RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

# Price arrives as text with a currency symbol, e.g "£51.77"
df["price"] = df["price"].str.replace("£", "", regex=False).astype(float)   # regex=False treats £ as a character

# Ratign is a word on the page; store it as a number so it can be aggregated
df["rating"] = df["rating"].map(RATING_MAP)

# Every row says "In stock", tells us nothign so delete
df = df.drop(columns=["availability"])

df["title"] = df["title"].str.strip()

print(df.dtypes)
print()
print(df.head())
print()
print(df["price"].describe())
print()
print("Unmapped ratings:", df["rating"].isna().sum())

df.to_csv("data/books_clean.csv", index=False)
print(f"\nSaved {len(df)} rows to data/books_clean.csv")