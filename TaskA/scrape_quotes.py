"""
scraper_quotes.py - Quotes Scraping Module
Scrapes quotes and makes data available for import
"""

import requests
from bs4 import BeautifulSoup
import time

base_url = "http://quotes.toscrape.com/page/{}/"


def scrape_page(url):
    """
    Scrape quotes from a single page
    
    Args:
        url: Page URL to scrape
    
    Returns:
        List of quote dictionaries
    """
    try:
        response = requests.get(url, timeout=10)
        
        if response.status_code != 200:
            print(f"  ✗ Failed to fetch {url}")
            return []
        
        soup = BeautifulSoup(response.content, 'html.parser')
        quotes = soup.find_all('div', class_='quote')
        
        page_data = []
        
        for quote in quotes:
            # Extract text
            text_elem = quote.find('span', class_='text')
            text = text_elem.get_text(strip=True) if text_elem else ""
            
            # Extract author
            author_elem = quote.find('small', class_='author')
            author = author_elem.get_text(strip=True) if author_elem else ""
            
            # Extract tags
            tag_elems = quote.find_all('a', class_='tag')
            tags = [tag.get_text(strip=True) for tag in tag_elems]
            
            quote_dict = {
                'text': text,
                'author': author,
                'tags': ', '.join(tags),
                'category': tags[0] if tags else 'General',
                'url': url
            }
            
            page_data.append(quote_dict)
        
        print(f"  ✓ Scraped {len(page_data)} quotes")
        return page_data
    
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return []


def scrape_all_quotes(num_pages=10):
    """
    Scrape quotes from multiple pages
    
    Args:
        num_pages: Number of pages to scrape
    
    Returns:
        List of all quote dictionaries
    """
    all_data = []
    
    print(f"Starting to scrape {num_pages} pages...\n")
    
    for page_num in range(1, num_pages + 1):
        url = base_url.format(page_num)
        print(f"Scraping page {page_num}: {url}")
        
        page_data = scrape_page(url)
        all_data.extend(page_data)
        
        # Be polite - wait between requests
        time.sleep(1)
    
    print(f"\n✓ Scraped {len(all_data)} total quotes.")
    
    return all_data


# Initialize all_data when module is imported (Method 1)
all_data = []

# Only run scraping if this file is executed directly
if __name__ == "__main__":
    print("Running scraper_quotes.py directly...\n")
    
    # Scrape data
    all_data = scrape_all_quotes(num_pages=10)
    
    # Preview first quote
    if all_data:
        print("\nSample quote:")
        print(f"Text: {all_data[0]['text']}")
        print(f"Author: {all_data[0]['author']}")
        print(f"Category: {all_data[0]['category']}")
        print(f"URL: {all_data[0]['url']}")