from bs4 import BeautifulSoup
from tqdm import tqdm

from utils.request_manager import RequestManager


BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


def scrape_books(pages=3):
    manager = RequestManager()
    results = []

    for page in tqdm(range(1, 51), desc="Scraping pages"):
        url = BASE_URL.format(page)
        print(f"Scraping page {page}...")

        response = manager.get(url)

        if response is None:
            print(f"Skipping page {page} because all retries failed.")
            continue

        soup = BeautifulSoup(response.text, "lxml")
        books = soup.find_all("article", class_="product_pod")

        for book in tqdm(books):
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text

            results.append({
                "title": title,
                "price": price,
                "source": "html_scraper"
            })

    print(f"Collected {len(results)} books from HTML pages")
    return results