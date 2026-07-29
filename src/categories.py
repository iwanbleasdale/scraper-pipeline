from bs4 import BeautifulSoup

with open("data/sample.html", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), "lxml")

# grabs each category's name and URL from the sidebar menu, the nested "ul ul" skips the parent "Books" entry and gets only the 50 real categories
links = soup.select("div.side_categories ul ul li a")

print(len(links))

for link in links[:5]:
    print(link.text.strip(), "->", link["href"])