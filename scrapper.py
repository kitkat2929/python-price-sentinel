import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime
import os

# Professional Practice: Monitoring multiple products
PRODUCT_URLS = [
    "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
    "http://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html"
]

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}

def scrape_product(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            return {
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Product": soup.find('h1').get_text(),
                "Price": soup.find('p', class_='price_color').get_text(),
                "URL": url
            }
    except Exception as e:
        print(f"Error scraping {url}: {e}")
    return None

if __name__ == "__main__":
    new_data = []
    for url in PRODUCT_URLS:
        result = scrape_product(url)
        if result:
            new_data.append(result)

    if new_data:
        df = pd.DataFrame(new_data)
        file_path = "price_history.csv"

        # Professional Step: Append to CSV if it exists, otherwise create it
        if not os.path.isfile(file_path):
            df.to_csv(file_path, index=False)
        else:
            df.to_csv(file_path, mode='a', index=False, header=False)

        print(f"Updated {file_path} with {len(new_data)} entries.")
