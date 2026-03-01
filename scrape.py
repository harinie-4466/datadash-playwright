from playwright.sync_api import sync_playwright
import re

seeds = range(48, 58)

total_sum = 0

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    for seed in seeds:

        url = f"https://sanand0.github.io/tdsdata/table_scrape.html?seed={seed}"

        print("Visiting:", url)

        page.goto(url)

        page.wait_for_timeout(2000)

        tables = page.query_selector_all("table")

        for table in tables:
            text = table.inner_text()

            numbers = re.findall(r'\d+', text)

            numbers = [int(n) for n in numbers]

            total_sum += sum(numbers)

    browser.close()

print("FINAL TOTAL =", total_sum)
