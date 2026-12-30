import re
from decimal import Decimal, InvalidOperation


BOOK_SOURCES = {"html_scraper", "async_scraper"}


def clean_price(value):

    if value is None:
        return None

    text = str(value).strip()
    text = text.replace("Â£", "").replace("£", "")

    if not re.fullmatch(r"\d+(?:\.\d{1,2})?", text):
        return None

    try:
        amount = Decimal(text)

        if not amount.is_finite() or amount < 0:
            return None

        return float(amount)

    except InvalidOperation:
        return None


def validate_records(records):

    unique_records = {}

    stats = {
        "input_records": 0,
        "valid_records": 0,
        "invalid_records": 0,
        "duplicates_removed": 0
    }

    for record in records:

        stats["input_records"] += 1

        if not isinstance(record, dict):
            stats["invalid_records"] += 1
            continue

        title = record.get("title")
        source = record.get("source")

        if not isinstance(title, str) or not title.strip():
            stats["invalid_records"] += 1
            continue

        title = " ".join(title.split())

        cleaned = {
            "title": title,
            "price": None,
            "currency": None,
            "author": None,
            "source_id": None,
            "record_type": None,
            "sources": [source]
        }

        if source in BOOK_SOURCES:

            price = clean_price(record.get("price"))

            if price is None:
                stats["invalid_records"] += 1
                continue

            cleaned["price"] = price
            cleaned["currency"] = "GBP"
            cleaned["record_type"] = "book"

            key = ("book", title.casefold(), price)

        elif source == "api_scraper":

            source_id = record.get("source_id")

            if source_id is None:
                stats["invalid_records"] += 1
                continue

            cleaned["source_id"] = str(source_id)
            cleaned["record_type"] = "api_post"

            key = ("api_post", str(source_id))

        elif source == "selenium_scraper":

            author = record.get("author")

            if not isinstance(author, str) or not author.strip():
                stats["invalid_records"] += 1
                continue

            author = " ".join(author.split())

            cleaned["author"] = author
            cleaned["record_type"] = "quote"

            key = ("quote", title.casefold(), author.casefold())

        else:
            stats["invalid_records"] += 1
            continue

        if key in unique_records:

            stats["duplicates_removed"] += 1

            existing = unique_records[key]

            if source not in existing["sources"]:
                existing["sources"].append(source)

            continue

        unique_records[key] = cleaned

    cleaned_records = list(unique_records.values())

    stats["valid_records"] = len(cleaned_records)

    return cleaned_records, stats