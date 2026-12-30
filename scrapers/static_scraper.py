from bs4 import BeautifulSoup
from tqdm import tqdm

from utils.request_manager import RequestManager
from config import STATIC_PAGES


BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


def scrape_books(pages=STATIC_PAGES):
    manager = RequestManager()
    results = []

    for page in tqdm(range(1, pages + 1), desc="Scraping pages"):
        url = BASE_URL.format(page)

        response = manager.get(url)

        if response is None:
            print(f"Skipping page {page}: all retries failed.")
            continue

        soup = BeautifulSoup(
            response.content,
            "lxml",
            from_encoding="utf-8"
        )

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title_element = book.select_one("h3 a")
            price_element = book.select_one("p.price_color")

            if not title_element or not price_element:
                continue

            results.append({
                "title": title_element.get("title"),
                "price": price_element.get_text(strip=True),
                "source": "html_scraper"
            })

    print(f"Collected {len(results)} books from HTML pages")

    return results