import sqlite3
import json

from pathlib import Path
from contextlib import closing


DEFAULT_DB_PATH = Path("data") / "dataset.db"


def save_to_sqlite(records, db_path=DEFAULT_DB_PATH):

    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(db_path)) as connection:

        with connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS records (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    price REAL,
                    currency TEXT,
                    author TEXT,
                    source_id TEXT,
                    record_type TEXT NOT NULL,
                    sources TEXT NOT NULL
                )
            """)

            # Replace the previous dataset with the latest snapshot.
            connection.execute("DELETE FROM records")

            rows = [
                (
                    record["title"],
                    record.get("price"),
                    record.get("currency"),
                    record.get("author"),
                    record.get("source_id"),
                    record["record_type"],
                    json.dumps(
                        record["sources"],
                        ensure_ascii=False
                    )
                )
                for record in records
            ]

            connection.executemany("""
                INSERT INTO records (
                    title,
                    price,
                    currency,
                    author,
                    source_id,
                    record_type,
                    sources
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, rows)

            count = connection.execute(
                "SELECT COUNT(*) FROM records"
            ).fetchone()[0]

    print(f"Saved {count} records to SQLite: {db_path}")

    return count