
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Public demo website
url = "https://books.toscrape.com/"

response = requests.get(url, timeout=20)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

books = []

# Extract book information
for item in soup.select("article.product_pod"):
    title = item.h3.a["title"]
    price = item.select_one(".price_color").get_text(strip=True)
    rating = item.p.get("class")[1]

    books.append({
        "Title": title,
        "Price": price,
        "Rating": rating
    })

# Create DataFrame
df = pd.DataFrame(books)

print("WEB DATA EXTRACTION")
print(df.head())

# Clean data
df["Price"] = df["Price"].str.extract(r"([0-9]+(?:\.[0-9]+)?)").astype(float)

df = df.drop_duplicates()

# Summary
print("\nDATA SUMMARY")
print(df.describe(include="all"))

print("\nAverage Book Price:", df["Price"].mean())
print("\nRating Distribution:")
print(df["Rating"].value_counts())

# Save CSV
df.to_csv("scraped_books.csv", index=False)

# Save report
with open("Web_Analysis_Report.txt", "w") as file:
    file.write("WEB DATA EXTRACTION REPORT\n\n")
    file.write(str(df.describe(include="all")))
    file.write("\n\nRating Distribution:\n")
    file.write(str(df["Rating"].value_counts()))

print("\nWEB DATA EXTRACTION COMPLETED!")
