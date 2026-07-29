import time
import requests
from bs4 import BeautifulSoup
import pandas as pd


BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


def fetch_page(page_number):
    """Fetch one page of results and return its HTML, or None if it fails"""
    url = BASE_URL.format(page_number)

    try:
        response = requests.get(url, timeout=10)    # give up after 10 seconds
        response.raise_for_status()                 # turns bad status code into an error
    except requests.RequestException as e:
        print(f" Failed on page {page_number}: {e}")
        return None
    
    response.encoding = "utf-8"
    return response.text


def parse_page(html):
    """Extract every book on a page as a list of dictionaries."""
    soup = BeautifulSoup(html, "lxml")
    books = soup.find_all("article", class_="product_pod")

    results = []
    for book in books:
        results.append({
            "title": book.h3.a["title"],
            "price": book.find("p", class_="price_color").text,
            "availability":book.find("p", class_="instock availability").text.strip(),
            "rating": book.find("p", class_="star-rating")["class"][1],
        })
    return results


all_books = []

for page in range(1,51):
    print(f"Fetching page {page}...")
    html = fetch_page(page)

    if html is None:
        continue

    all_books.extend(parse_page(html))
    time.sleep(1)                       # pauses a second between requests (politeness)

print(f"Collected {len(all_books)} books")
print(all_books[0])


df = pd.DataFrame(all_books)
df.to_csv("data/books_raw.csv", index=False)
print(f"Saved {len(df)} rows to data/books_raw.csv")