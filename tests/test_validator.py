import unittest

from validator import clean_price, validate_records


class TestPriceValidation(unittest.TestCase):

    def test_valid_price(self):
        self.assertEqual(clean_price("12.50"), 12.50)

    def test_currency_symbol(self):
        self.assertEqual(clean_price("£15.99"), 15.99)

    def test_invalid_price(self):
        self.assertIsNone(clean_price("invalid"))

    def test_negative_price(self):
        self.assertIsNone(clean_price("-10.00"))

    def test_missing_price(self):
        self.assertIsNone(clean_price(None))


class TestRecordValidation(unittest.TestCase):

    def test_valid_book(self):

        records = [{
            "title": "Sample Book",
            "price": "12.50",
            "source": "html_scraper"
        }]

        data, stats = validate_records(records)

        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["price"], 12.50)
        self.assertEqual(data[0]["currency"], "GBP")

    def test_empty_title(self):

        records = [{
            "title": "",
            "source": "html_scraper"
        }]

        data, stats = validate_records(records)

        self.assertEqual(len(data), 0)
        self.assertEqual(stats["invalid_records"], 1)

    def test_duplicate_books(self):

        records = [
            {
                "title": "Sample Book",
                "price": "12.50",
                "source": "html_scraper"
            },
            {
                "title": "Sample Book",
                "price": "12.50",
                "source": "async_scraper"
            }
        ]

        data, stats = validate_records(records)

        self.assertEqual(len(data), 1)
        self.assertEqual(stats["duplicates_removed"], 1)
        self.assertEqual(len(data[0]["sources"]), 2)

    def test_api_record(self):

        records = [{
            "title": "Sample Post",
            "source_id": 1,
            "source": "api_scraper"
        }]

        data, stats = validate_records(records)

        self.assertEqual(data[0]["record_type"], "api_post")
        self.assertIsNone(data[0]["price"])

    def test_quote_record(self):

        records = [{
            "title": "Sample Quote",
            "author": "Sample Author",
            "source": "selenium_scraper"
        }]

        data, stats = validate_records(records)

        self.assertEqual(data[0]["record_type"], "quote")
        self.assertEqual(data[0]["author"], "Sample Author")


if __name__ == "__main__":
    unittest.main()