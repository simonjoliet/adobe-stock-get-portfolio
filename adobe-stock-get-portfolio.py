import os
import time
import sys
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://contributor.stock.adobe.com/en/portfolio?limit=100&page={page}&sort_by=create_desc"
OUTPUT_DIR = "./checkout"
MAX_RETRIES = 3
DELAY_BETWEEN_PAGES = 2  # seconds


def create_driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    driver = webdriver.Chrome(options=chrome_options)
    return driver


def save_html(content, page_number):
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
    filename = os.path.join(OUTPUT_DIR, f"portfolio_{page_number}.html")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Saved page {page_number} -> {filename}")


def load_page_with_retry(driver, url):
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            driver.get(url)
            time.sleep(3)  # allow JS to fully render
            return driver.page_source
        except WebDriverException as e:
            print(f"Attempt {attempt} failed: {e}")
            time.sleep(2)
    raise Exception(f"Failed to load {url} after {MAX_RETRIES} attempts")


def main():
    driver = create_driver()

    print("\nOpening browser for manual login...")
    driver.get(BASE_URL.format(page=1))

    input("\n👉 Please log in manually in the browser.\n"
          "Once fully logged in and portfolio page is visible, press ENTER here to continue...\n")

    page_number = 1

    while True:
        print(f"\nProcessing page {page_number}...")

        url = BASE_URL.format(page=page_number)
        html_content = load_page_with_retry(driver, url)

        # Check if next page contains "No items"
        next_page_url = BASE_URL.format(page=page_number + 1)
        next_page_content = load_page_with_retry(driver, next_page_url)

        if "No items" in next_page_content:
            print("\nReached last page. Stopping.")
            save_html(html_content, page_number)
            break

        save_html(html_content, page_number)

        page_number += 1
        time.sleep(DELAY_BETWEEN_PAGES)

    driver.quit()
    print("\nDone.")


if __name__ == "__main__":
    main()
