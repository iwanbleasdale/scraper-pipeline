from bs4 import BeautifulSoup

with open("data/sample.html") as f:
    html = f.read()

# turns raw text into searchable structure
soup = BeautifulSoup(html, "lxml")

# gets every match
books = soup.find_all("article", class_="product_pod")

print(len(books))

# creates an empty list
books_data = []

# pulls the title, price, availability and rating out of each book block and prints them
for book in books:
    title = book.h3.a["title"]                                                  # walks down <a> tag and reads the title attribute rather than the link text, which is truncated with "..."
    price = book.find("p", class_="price_color").text                           # 'find' gets first match inside block it's on, '.text' pulls out visible text between tags
    availability = book.find("p", class_="instock availability").text.strip()   # '.strip()' removes whitespace from both ends
    rating = book.find("p", class_="star-rating")["class"][1]                   # star rating is encoded in the CSS class, e.g. "star-rating Three"

    # adds to the list each time round the loop
    books_data.append({
        "title": title,
        "price": price,
        "availability": availability,
        "rating": rating,
    })

print(len(books_data))
print(books_data[0])