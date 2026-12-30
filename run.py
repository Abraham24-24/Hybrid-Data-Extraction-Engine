import pandas as pd
import asyncio
import os

from dotenv import load_dotenv

from scrapers.static_scraper import scrape_books
from scrapers.async_scraper import async_scrape_books
from scrapers.api_scraper import fetch_api_data
from scrapers.selenium_scraper import selenium_scrape_books

from utils.logger import setup_logger
from config import ENABLE_SELENIUM


# Load environment variables (.env file)
load_dotenv()

logger = setup_logger()


def save_data(data):

        os.makedirs("data", exist_ok=True)

    df = pd.DataFrame(data)

    df.to_csv(
        "data/dataset.csv",
        index=False,
        encoding="utf-8-sig"
    )

    df.to_json(
        "data/dataset.json",
        orient="records",
        indent=2
    )

    logger.info(f"Saved {len(df)} rows to dataset")


async def main():

    logger.info("Starting hybrid extraction pipeline")

    # Static scraping
    html_data = scrape_books()

    # Async scraping
    async_data = await async_scrape_books()

    # API scraping
    api_data = fetch_api_data()

    # Selenium scraping (optional)
    selenium_data = []

    if ENABLE_SELENIUM:
        selenium_data = selenium_scrape_books()

    # Combine all data
    combined_data = html_data + async_data + api_data + selenium_data

    save_data(combined_data)

    logger.info("Pipeline completed successfully")


if __name__ == "__main__":
    asyncio.run(main())
