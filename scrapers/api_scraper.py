import requests


def fetch_api_data():

    print("Fetching data from API...")

    url = "https://jsonplaceholder.typicode.com/posts"

    response = requests.get(url)

    data = response.json()[:10]

    results = []

    for item in data:

        results.append({
            "title": item["title"],
            "price": "API_DATA",
            "source": "api_scraper"
        })

    print(f"Collected {len(results)} API records")

    return results