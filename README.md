Note: this in now retired; please refer to https://github.com/simonjoliet/get-stock-inventory

# Adobe Stock Portfolio Scraper

## Overview
This script automates the extraction of your Adobe Stock Contributor portfolio pages and saves them as HTML files locally.

It uses Selenium to load fully rendered pages (including JavaScript content), allowing you to capture your entire portfolio for stock picture inventory management.

## Features
- Manual login flow (secure, no credential storage)
- Automatic pagination handling
- Retry logic for failed page loads
- Saves fully rendered HTML (JS included)
- Stops automatically when no more items are found

## How It Works
1. Opens a Chrome browser window
2. Prompts you to log in manually to Adobe Stock Contributor
3. Iterates through portfolio pages
4. Saves each page as an HTML file
5. Stops when it detects the last page ("No items")

## Installation / Dependencies
Install Selenium
```
pip install selenium

```
Install ChromeDriver
Download ChromeDriver matching your Chrome version:
https://chromedriver.chromium.org/

Ensure it's in your PATH

## Usage

Run the script:
```
python adobe-stock-get-portfolio.py
```
Then:

- A browser window will open
- Log in manually to your Adobe Stock Contributor account
- Then press ENTER in the terminal
- The script will start downloading pages

## Output

HTML files are saved in:

```
./checkout/
```

Example:
```
portfolio_1.html
portfolio_2.html
...
```
Configuration

You can tweak the following variables in the script:
```
OUTPUT_DIR = "./checkout"
MAX_RETRIES = 3
DELAY_BETWEEN_PAGES = 2
```
### Limitations
- Requires manual login (by design, for security)
- Depends on Adobe’s page structure (may break if UI changes)
- Uses static detection ("No items") to stop pagination

## Disclaimer

This tool is intended for personal use only. Make sure you comply with Adobe's terms of service when using automation tools.
