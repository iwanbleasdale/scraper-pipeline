from bs4 import BeautifulSoup

with open("data/sample.html") as f:
    html = f.read()

# turns raw text into searchable structure
soup = BeautifulSoup(html, "lxml")

# gets every match
books = soup.find_all("article", class_="product_pod")

print(len(books))

# pulls the title and price out of each book block and print them
for book in books:
    title = book.h3.a["title"]                          # walks down <a> tag and reads the title attribute rather than the link text, which is truncated with "..."
    price = book.find("p", class_="price_color").text   # 'find' gets first match inside block it's on, '.text' pulls out visible text between tags
    print(title, "|", price)