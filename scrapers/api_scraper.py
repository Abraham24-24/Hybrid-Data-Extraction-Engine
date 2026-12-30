import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_api_data(limit=10):

    print("Fetching data from API...")

    try:
        response = requests.get(API_URL, timeout=15)
        response.raise_for_status()

        data = response.json()

    except (requests.RequestException, ValueError) as error:
        raise RuntimeError(f"API extraction failed: {error}") from error

    if not isinstance(data, list):
        raise ValueError("Unexpected API response format.")

    results = []

    for item in data:

        if len(results) >= limit:
            break

        if not isinstance(item, dict):
            continue

        title = item.get("title")
        record_id = item.get("id")

        if not isinstance(title, str) or not title.strip():
            continue

        if record_id is None:
            continue

        results.append({
            "title": title.strip(),
            "price": None,
            "source": "api_scraper",
            "source_id": record_id
        })

    print(f"Collected {len(results)} API records")

    return results