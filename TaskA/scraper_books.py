"""
scraper_books.py - Books to Scrape Module
Scrapes book titles as text samples for NLP
"""

import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
import json

BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"

def scrape_page(url):
    """Scrape one page of book titles"""
    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            print(f"✗ Failed to fetch {url}")
            return []

        soup = BeautifulSoup(response.content, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        page_data = []

        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").get_text(strip=True)
            availability = book.find("p", class_="instock availability").get_text(strip=True)

            page_data.append({
                "text": title,
                "price": price,
                "availability": availability,
                "source": "Books to Scrape",
                "url": url
            })

        print(f"✓ Scraped {len(page_data)} books")
        return page_data

    except Exception as e:
        print(f"✗ Error: {e}")
        return []

def scrape_all_books(num_pages=50):
    """Scrape multiple pages"""
    all_data = []

    print(f"Starting to scrape {num_pages} pages...\n")

    for page in range(1, num_pages + 1):
        url = BASE_URL.format(page)
        print(f"Scraping page {page}: {url}")
        page_data = scrape_page(url)
        all_data.extend(page_data)
        time.sleep(1)

    print(f"\n✓ Scraped {len(all_data)} total book titles")
    return all_data

if __name__ == "__main__":
    all_data = scrape_all_books(num_pages=50)

    # Save to CSV
    df = pd.DataFrame(all_data)
    df.to_csv("scraped_books.csv", index=False, encoding="utf-8")
    print("✓ Saved scraped_books.csv")

    # Save to JSON
    with open("scraped_books.json", "w", encoding="utf-8") as f:
        json.dump(all_data, f, ensure_ascii=False, indent=4)
    print("✓ Saved scraped_books.json")

    # Preview
    if all_data:
        print("\nSample record:")
        print(all_data[0])
