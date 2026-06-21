import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

# Website URL
url = "https://books.toscrape.com/"

# Browser headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Send request
response = requests.get(url, headers=headers)

# Check connection
if response.status_code != 200:
    print("Error:", response.status_code)
    exit()

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all books
books = soup.find_all("article", class_="product_pod")

print("Books found:", len(books))

data = []

# Extract data
for book in books:
    title = book.h3.a["title"]

    # Get price text
    price = book.find("p", class_="price_color").text.strip()

    # Keep only numbers and decimal point
    price = re.sub(r"[^0-9.]", "", price)

    data.append({
        "Title": title,
        "Price": float(price)
    })

# Create DataFrame
df = pd.DataFrame(data)

# Display first rows
print("\nFirst 5 Records:")
print(df.head())

# Save CSV
df.to_csv("books_data.csv", index=False, encoding="utf-8-sig")

print("\nData saved successfully!")
print("File Name: books_data.csv")
print("Total Books Scraped:", len(df))