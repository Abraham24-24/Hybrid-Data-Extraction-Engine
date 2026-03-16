from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time


def selenium_scrape_books():

    print("Running Selenium scraper...")

    options = Options()
    options.add_argument("--headless")

    driver = webdriver.Chrome(options=options)

    url = "https://quotes.toscrape.com/js/"
    driver.get(url)

    time.sleep(2)

    quotes = driver.find_elements(By.CLASS_NAME, "quote")

    results = []

    for quote in quotes:

        text = quote.find_element(By.CLASS_NAME, "text").text
        author = quote.find_element(By.CLASS_NAME, "author").text

        results.append({
            "title": text,
            "price": "SELENIUM_DATA",
            "source": "selenium_scraper"
        })

    driver.quit()

    print(f"Collected {len(results)} JS-rendered quotes")

    return results