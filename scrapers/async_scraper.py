import asyncio
import aiohttp

from bs4 import BeautifulSoup
from tqdm import tqdm

from config import (
    ASYNC_PAGES,
    ASYNC_CONCURRENCY,
    REQUEST_RETRIES,
    REQUEST_DELAY
)


BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


async def fetch_page(session, url):

    for attempt in range(REQUEST_RETRIES):

        try:
            async with session.get(url) as response:
                response.raise_for_status()
                return await response.text()

        except aiohttp.ClientResponseError as error:

            if 400 <= error.status < 500:
                print(f"Request rejected: {error.status} - {url}")
                return None

            print(f"HTTP error: {error}")

        except (aiohttp.ClientError, asyncio.TimeoutError) as error:

            print(
                f"Request failed "
                f"({attempt + 1}/{REQUEST_RETRIES}): {error}"
            )

        if attempt < REQUEST_RETRIES - 1:
            await asyncio.sleep(REQUEST_DELAY * (attempt + 1))

    return None


async def scrape_single_page(session, page):

    url = BASE_URL.format(page)

    html = await fetch_page(session, url)

    if html is None:
        print(f"Skipping page {page}")
        return []

    soup = BeautifulSoup(html, "lxml")
    books = soup.find_all("article", class_="product_pod")

    results = []

    for book in books:

        title_element = book.select_one("h3 a")
        price_element = book.select_one("p.price_color")

        if not title_element or not price_element:
            continue

        results.append({
            "title": title_element.get("title"),
            "price": price_element.get_text(strip=True),
            "source": "async_scraper"
        })

    return results


async def async_scrape_books(
    pages=ASYNC_PAGES,
    concurrency=ASYNC_CONCURRENCY
):

    connector = aiohttp.TCPConnector(limit=concurrency)
    timeout = aiohttp.ClientTimeout(total=15)

    async with aiohttp.ClientSession(
        connector=connector,
        timeout=timeout
    ) as session:

        tasks = [
            scrape_single_page(session, page)
            for page in range(1, pages + 1)
        ]

        results = []

        for task in tqdm(
            asyncio.as_completed(tasks),
            total=len(tasks),
            desc="Async scraping"
        ):
            page_data = await task
            results.extend(page_data)

    print(f"Collected {len(results)} books with async scraping")

    return results