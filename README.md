# Book Catalogue Scraper

A data pipeline that scrapes a book catalogue, cleans the extracted data, and loads it into a
normalised SQLite database ready for analysis.

Built as a learning project to work through the full path from raw HTML to queryable data.


## What it does

Scrapes 1,000 books across 50 categoories from [books.toscrape.com](https://books.toscrape.com),
capturing title, price, star rating and category. Result is a two-table SQLite database with a
foreign key relationship.


## Pipeline

| Stage | Script | Output |
|---|---|---|
| Fetch and parse | `src/scrape_books.py` | `data/books_raw.csv` |
| Clean | `src/clean.py` | `data/books_clean.csv` |
| Load | `src/load_db.py` | `data/books.db` |


## Runnign it

```
python3 -m venv .venv
source .venv/bin/activate
pipinstall -r requirements.txt

python3 src/scrape_books.py
python3 src/clean.py
python3 src/load_db.py
```

~2mins to run (mostly rate limiting)


## Schema

```
categories                    books
----------                    -----
category_id  INTEGER PK       book_id      INTEGER PK
name         TEXT UNIQUE      title        TEXT
                              price        REAL
                              rating       INTEGER
                              category_id  INTEGER FK -> categories
```

`UNIQUE (title, category_id)` on `books` makes the load idempotent.


## Design decisions

**Raw output is stored before cleaning.** Transformations can be changed and re-run against data
already collected, rather than re-scraping. Also keeps an auditable record of what the source
returned

**Scraped by category rather than by book.** Category isn't on the listing pages, only on
individual book pages. Instead of cumbersomely visiting all 1,000 book pages, scraped the 50
category sections.

**Encoding set explicitly at fetch.** Server doesn't declare a charset, so the default encoding
mangled `£` symbol. Fixed at point of entry.

**Rating converted from CSS class to integer.** Rating isn't present as text anywhere on page, is
instead encoded in a class name (`star-rating Three`) so it's read from the class and mapped to a
a number to be aggregatable.

**Availability column dropped.** All 1,000 rows read "In stock". A column with one
distinct value can't distinguish between rows, so it carries no information.

**Failures are logged and skipped, not fatal.** Each request has a timeout and an explicit status
check. Failed page costs 20 records rather than a whole run.

**Parameterised queries throughout.** No SQL built by string concatenation.
