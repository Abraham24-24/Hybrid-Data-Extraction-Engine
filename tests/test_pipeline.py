import unittest
import asyncio
import argparse
import tempfile
import os
import json
import csv
import sqlite3
import logging

from pathlib import Path
from contextlib import closing
from unittest.mock import patch, AsyncMock

from run import main


class TestPipeline(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.original_dir = os.getcwd()

        self.addCleanup(self.temp_dir.cleanup)
        self.addCleanup(os.chdir, self.original_dir)

        os.chdir(self.temp_dir.name)

    def run_pipeline(
        self,
        skip_selenium=False,
        empty_static=False
    ):

        static_records = [] if empty_static else [{
            "title": "Sample Book",
            "price": "12.50",
            "source": "html_scraper"
        }]

        async_records = [{
            "title": "Sample Book",
            "price": "12.50",
            "source": "async_scraper"
        }]

        api_records = [{
            "title": "Sample Post",
            "source_id": 1,
            "source": "api_scraper"
        }]

        selenium_records = [{
            "title": "Sample Quote",
            "author": "Sample Author",
            "source": "selenium_scraper"
        }]

        args = argparse.Namespace(
            static_pages=1,
            async_pages=1,
            concurrency=1,
            api_limit=1,
            skip_selenium=skip_selenium
        )

        logger = logging.getLogger("pipeline_test")

        with (
            patch(
                "run.setup_logger",
                return_value=logger
            ),
            patch(
                "run.scrape_books",
                return_value=static_records
            ),
            patch(
                "run.async_scrape_books",
                new_callable=AsyncMock,
                return_value=async_records
            ),
            patch(
                "run.fetch_api_data",
                return_value=api_records
            ),
            patch(
                "run.selenium_scrape_books",
                return_value=selenium_records
            ) as selenium_mock,
            patch("run.ENABLE_SELENIUM", True)
        ):

            asyncio.run(main(args))

            return selenium_mock.called

    def test_complete_pipeline(self):

        selenium_called = self.run_pipeline()

        self.assertTrue(selenium_called)

        self.assertTrue(
            Path("data/dataset.csv").exists()
        )

        self.assertTrue(
            Path("data/dataset.json").exists()
        )

        self.assertTrue(
            Path("data/dataset.db").exists()
        )

        with open(
            "data/dataset.json",
            encoding="utf-8"
        ) as file:

            json_records = json.load(file)

        with open(
            "data/dataset.csv",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            csv_records = list(csv.DictReader(file))

        with closing(
            sqlite3.connect("data/dataset.db")
        ) as conn:

            database_count = conn.execute(
                "SELECT COUNT(*) FROM records"
            ).fetchone()[0]

        self.assertEqual(len(json_records), 3)
        self.assertEqual(len(csv_records), 3)
        self.assertEqual(database_count, 3)

        book = next(
            record for record in json_records
            if record["record_type"] == "book"
        )

        self.assertEqual(
            set(book["sources"]),
            {"html_scraper", "async_scraper"}
        )

    def test_skip_selenium(self):

        selenium_called = self.run_pipeline(
            skip_selenium=True
        )

        self.assertFalse(selenium_called)

        with open(
            "data/dataset.json",
            encoding="utf-8"
        ) as file:

            records = json.load(file)

        self.assertEqual(len(records), 2)

    def test_empty_source_failure(self):

        with self.assertRaises(RuntimeError):

            self.run_pipeline(empty_static=True)

        self.assertFalse(
            Path("data/dataset.json").exists()
        )


if __name__ == "__main__":
    unittest.main()