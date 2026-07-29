import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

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


# Test on a single category first
test_url = urljoin(BASE_URL, "catalogue/category/books/travel_2/index.html")

html = fetch (test_url)
books = parse_books(html, "Travel")

print(f"Found {len(books)} books")
print(books[0])