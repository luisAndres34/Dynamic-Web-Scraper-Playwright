"""
Project: Dynamic Web Scraper (Playwright)
Description: Handles JavaScript-rendered content and exports data to Excel.
Author: [Your Name]
Date: April 2026
"""

import asyncio
import pandas as pd
from playwright.async_api import async_playwright

async def scrape_dynamic_data():
    async with async_playwright() as p:
        print("Launching browser...")
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Site designed for testing scraping with JS
        url = "https://www.scrapethissite.com/pages/ajax-javascript/"
        print(f"Navigating to: {url}")
        await page.goto(url)

        # 1. Interaction: Click on the '2015' link to load data
        print("Clicking on 2015 data...")
        await page.click("a#2015")

        # 2. Wait: Crucial step. We wait for the table to be visible
        print("Waiting for data to load...")
        await page.wait_for_selector(".table")

        # 3. Extraction: Get all film titles and nominations
        print("Extracting data...")
        titles = await page.query_selector_all(".film-title")
        nominations = await page.query_selector_all(".film-nominations")

        movie_list = []
        for i in range(len(titles)):
            movie_list.append({
                "Title": await titles[i].inner_text(),
                "Nominations": await nominations[i].inner_text()
            })

        # 4. Storage: Use Pandas to save to Excel
        df = pd.DataFrame(movie_list)
        output_file = "oscars_2015_dynamic.xlsx"
        df.to_excel(output_file, index=False)

        print(f"Success! {len(movie_list)} movies saved to {output_file}")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(scrape_dynamic_data())