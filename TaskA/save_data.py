import pandas as pd
import json

from scraper_books import scrape_all_books   # UPDATED import

def save_to_csv(all_data, filename='scraped_books.csv'):
    df = pd.DataFrame(all_data)
    df.to_csv(filename, index=False, encoding='utf-8')
    print(f"Data saved to {filename}")

def save_to_json(all_data, filename='scraped_books.json'):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(all_data, f, ensure_ascii=False, indent=4)
    print(f"Data saved to {filename}")

# Get fresh data by calling the function
all_data = scrape_all_books(num_pages=50)   # 50 pages ≈ 1000 books

save_to_csv(all_data, 'scraped_books.csv')
save_to_json(all_data, 'scraped_books.json')



"""from scrape_quotes import scrape_all_quotes

def save_to_csv(all_data, filename='scraped_quotes.csv'):
    df = pd.DataFrame(all_data)
    df.to_csv(filename, index=False, encoding='utf-8')
    print(f"Data saved to {filename}")

def save_to_json(all_data, filename='scraped_quotes.json'):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(all_data, f, ensure_ascii=False, indent=4)
    print(f"Data saved to {filename}")


# Get fresh data by calling the function
all_data = scrape_all_quotes(num_pages=10)

save_to_csv(all_data, 'scraped_quotes.csv')
save_to_json(all_data, 'scraped_quotes.json')"""
