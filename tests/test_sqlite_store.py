import unittest
import sqlite3
import json
import tempfile

from pathlib import Path
from contextlib import closing

from utils.sqlite_store import save_to_sqlite
from validator import validate_records


class TestSQLiteStorage(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.db_path = (
            Path(self.temp_dir.name) / "test_dataset.db"
        )

        self.records, _ = validate_records([
            {
                "title": "Sample Book",
                "price": "12.50",
                "source": "html_scraper"
            },
            {
                "title": "Sample Post",
                "source_id": 1,
                "source": "api_scraper"
            }
        ])

    def tearDown(self):
        self.temp_dir.cleanup()

    def query(self, sql):

        with closing(sqlite3.connect(self.db_path)) as conn:
            return conn.execute(sql).fetchall()

    def test_database_creation(self):

        save_to_sqlite(self.records, self.db_path)

        self.assertTrue(self.db_path.exists())

    def test_record_count(self):

        count = save_to_sqlite(
            self.records,
            self.db_path
        )

        self.assertEqual(count, 2)

        rows = self.query(
            "SELECT COUNT(*) FROM records"
        )

        self.assertEqual(rows[0][0], 2)

    def test_snapshot_replacement(self):

        save_to_sqlite(self.records, self.db_path)
        save_to_sqlite(self.records, self.db_path)

        rows = self.query(
            "SELECT COUNT(*) FROM records"
        )

        self.assertEqual(rows[0][0], 2)

    def test_source_preservation(self):

        save_to_sqlite(self.records, self.db_path)

        rows = self.query(
            "SELECT sources FROM records "
            "WHERE record_type = 'book'"
        )

        sources = json.loads(rows[0][0])

        self.assertEqual(sources, ["html_scraper"])

    def test_transaction_rollback(self):

        save_to_sqlite(self.records, self.db_path)

        with self.assertRaises(KeyError):

            save_to_sqlite(
                [{"invalid": True}],
                self.db_path
            )

        rows = self.query(
            "SELECT COUNT(*) FROM records"
        )

        self.assertEqual(rows[0][0], 2)


if __name__ == "__main__":
    unittest.main()