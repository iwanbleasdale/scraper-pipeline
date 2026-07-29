import sqlite3
import pandas as pd

DB_PATH = "data/books.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS categories (
    category_id INTEGER PRIMARY KEY,
    name        TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS books (
    book_id     INTEGER PRIMARY KEY,
    title       TEXT    NOT NULL,
    price       REAL    NOT NULL,
    rating      INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories(category_id),
    UNIQUE (title, category_id)
);
"""

df = pd.read_csv("data/books_clean.csv")

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")
conn.executescript(SCHEMA)

# Categories first, so books have something to point at
categories = sorted(df["category"].unique())
conn.executemany(
    "INSERT OR IGNORE INTO categories (name) VALUES (?)",
    [(c,) for c in categories],
)

# Read the ids back so books can reference them
lookup = dict(conn.execute("SELECT name, category_id FROM categories"))

rows = [
    (r.title, r.price, int(r.rating), lookup[r.category])
    for r in df.itertuples()
]

# INSERT OR REPLACE against the UNIQUE constraint makes re-running safe
conn.executemany(
    """INSERT OR REPLACE INTO books (title, price, rating, category_id)
       VALUES (?, ?, ?, ?)""",
    rows,
)

conn.commit()

print("categories:", conn.execute("SELECT COUNT(*) FROM categories").fetchone()[0])
print("books:", conn.execute("SELECT COUNT(*) FROM books").fetchone()[0])

conn.close()