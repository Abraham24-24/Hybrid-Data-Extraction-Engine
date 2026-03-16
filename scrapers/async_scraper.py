import aiohttp
import asyncio
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


async def fetch_page(session, url):
    async with session.get(url) as response:
        return await response.text()


async def scrape_single_page(session, page):
    url = BASE_URL.format(page)

    print(f"Async scraping page {page}")

    html = await fetch_page(session, url)

    soup = BeautifulSoup(html, "lxml")

    books = soup.find_all("article", class_="product_pod")

    results = []

    for book in books:

        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text

        results.append({
            "title": title,
            "price": price,
            "source": "async_scraper"
        })

    return results


async def async_scrape_books(pages=5, concurrency=3):

    connector = aiohttp.TCPConnector(limit=concurrency)

    async with aiohttp.ClientSession(connector=connector) as session:

        tasks = []

        for page in range(1, pages + 1):
            tasks.append(scrape_single_page(session, page))

        results = []

        for task in tqdm(asyncio.as_completed(tasks), total=len(tasks)):
            page_data = await task
            results.extend(page_data)

    print(f"Collected {len(results)} books with async scraping")

    return results