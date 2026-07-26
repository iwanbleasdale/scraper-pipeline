import requests

# stores address in a name for reuse
url = "https://books.toscrape.com/"

# fetches the page, stores everything that comes back in 'response'
response = requests.get(url)

# specifies character encoding
response.encoding = "utf-8"

# server's verdicts: 200 means fine, 404 means not found, 403 means blocked
print(response.status_code)

# 'response.text' is the raw HTML as a string, 'with(...)' writes the string to file
with open("data/sample.html", "w", encoding="utf-8") as f:
          f.write(response.text)

print("saved")