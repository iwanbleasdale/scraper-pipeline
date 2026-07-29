import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd

BASE_URL = "https://books.toscrape.com/"


def fetch(url):
    """Fetch a URL and return its HTML, or None if the request fails."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f" Failed: {url} - {e}")
        return None

    response.encoding = "utf-8"
    return response.text


def parse_books(html, category):
    """Extract every book on a page, tagged with the category it came from."""
    soup = BeautifulSoup(html, "lxml")

    results = []
    for book in soup.find_all("article", class_="product_pod"):
        results.append({
            "title": book.h3.a["title"],
            "price": book.find("p", class_="price_color").text,
            "rating": book.find("p", class_="star-rating")["class"][1],
            "category": category,
        })
    return results


def get_categories():
    """Return a list of (name, url) pairs for every category in the sidebar."""
    html = fetch(BASE_URL)
    soup = BeautifulSoup(html, "lxml")

    categories = []
    # nested "ul ul" skips parent "Books" and gets only the 50 real categories
    for link in soup.select("div.side_categories ul ul li a"):
        categories.append((link.text.strip(), urljoin(BASE_URL, link["href"])))
    return categories


def scrape_category(name, url):
    """Scrape every page of one category, following the 'next' link until it runs out."""
    books = []

    while url:
        html = fetch(url)
        if html is None:
            break

        books.extend(parse_books(html, name))

        soup = BeautifulSoup(html, "lxml")
        # The "next" link only exists while there are more pages — its absence ends the loop
        next_link = soup.select_one("li.next a")
        url = urljoin(url, next_link["href"]) if next_link else None

        time.sleep(1)

    return books


all_books = []

for name, url in get_categories():
    books = scrape_category(name, url)
    print(f"{name}: {len(books)}")
    all_books.extend(books)

print(f"\nCollected {len(all_books)} books")

df = pd.DataFrame(all_books)
df.to_csv("data/books_raw.csv", index=False)