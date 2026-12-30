import argparse
import asyncio
import json
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv

from scrapers.static_scraper import scrape_books
from scrapers.async_scraper import async_scrape_books
from scrapers.api_scraper import fetch_api_data
from scrapers.selenium_scraper import selenium_scrape_books

from utils.logger import setup_logger
from utils.sqlite_store import save_to_sqlite
from validator import validate_records

from config import (
    STATIC_PAGES,
    ASYNC_PAGES,
    ASYNC_CONCURRENCY,
    ENABLE_SELENIUM
)


def parse_args():

    parser = argparse.ArgumentParser(
        description="Hybrid Data Extraction Engine"
    )

    parser.add_argument(
        "--static-pages",
        type=int,
        choices=range(1, 51),
        default=STATIC_PAGES,
        metavar="1-50"
    )

    parser.add_argument(
        "--async-pages",
        type=int,
        choices=range(1, 51),
        default=ASYNC_PAGES,
        metavar="1-50"
    )

    parser.add_argument(
        "--concurrency",
        type=int,
        choices=range(1, 6),
        default=ASYNC_CONCURRENCY,
        metavar="1-5"
    )

    parser.add_argument(
        "--api-limit",
        type=int,
        choices=range(1, 101),
        default=10,
        metavar="1-100"
    )

    parser.add_argument(
        "--skip-selenium",
        action="store_true",
        help="Disable JavaScript-rendered page extraction"
    )

    return parser.parse_args()


def save_data(records, logger):

    data_dir = Path("data")
    data_dir.mkdir(parents=True, exist_ok=True)

    # CSV export
    csv_records = [
        {
            **record,
            "sources": "; ".join(record["sources"])
        }
        for record in records
    ]

    df = pd.DataFrame(csv_records)

    df.to_csv(
        data_dir / "dataset.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # JSON export
    with open(
        data_dir / "dataset.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            records,
            file,
            ensure_ascii=False,
            indent=2
        )

    # SQLite export
    save_to_sqlite(records, data_dir / "dataset.db")

    logger.info(f"Exported {len(records)} validated records")


async def main(args):

    load_dotenv()
    logger = setup_logger()

    logger.info("Starting hybrid extraction pipeline")

    html_data = scrape_books(pages=args.static_pages)

    async_data = await async_scrape_books(
        pages=args.async_pages,
        concurrency=args.concurrency
    )

    api_data = fetch_api_data(limit=args.api_limit)

    datasets = {
        "Static HTML": html_data,
        "Asynchronous": async_data,
        "API": api_data
    }

    if ENABLE_SELENIUM and not args.skip_selenium:

        datasets["Selenium"] = selenium_scrape_books()

    for name, records in datasets.items():

        logger.info(f"{name}: {len(records)} records")

        if not records:
            raise RuntimeError(f"{name} returned no records")

    combined_data = [
        record
        for records in datasets.values()
        for record in records
    ]

    cleaned_data, stats = validate_records(combined_data)

    if not cleaned_data:
        raise RuntimeError("No valid records available for export")

    logger.info("Data validation summary")

    for metric, value in stats.items():
        logger.info(f"{metric}: {value}")

    save_data(cleaned_data, logger)

    logger.info("Pipeline completed successfully")


if __name__ == "__main__":

    arguments = parse_args()
    asyncio.run(main(arguments))