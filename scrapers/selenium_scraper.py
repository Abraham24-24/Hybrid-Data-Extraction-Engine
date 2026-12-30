from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


SELENIUM_URL = "https://quotes.toscrape.com/js/"


def selenium_scrape_books():

    print("Running Selenium scraper...")

    options = Options()
    options.add_argument("--headless")

    results = []

    driver = webdriver.Chrome(options=options)

    try:
        driver.set_page_load_timeout(30)
        driver.get(SELENIUM_URL)

        quotes = WebDriverWait(driver, 15).until(
            EC.presence_of_all_elements_located(
                (By.CLASS_NAME, "quote")
            )
        )

        for quote in quotes:

            text_elements = quote.find_elements(
                By.CLASS_NAME, "text"
            )

            author_elements = quote.find_elements(
                By.CLASS_NAME, "author"
            )

            if not text_elements or not author_elements:
                continue

            results.append({
                "title": text_elements[0].text.strip(),
                "author": author_elements[0].text.strip(),
                "price": None,
                "source": "selenium_scraper"
            })

    finally:
        driver.quit()

    print(f"Collected {len(results)} JS-rendered quotes")

    return results