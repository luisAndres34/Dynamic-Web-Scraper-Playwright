***

# Dynamic Web Scraper (Playwright)

A Python-based asynchronous web scraper designed to handle and extract JavaScript-rendered content. Utilizing Playwright for browser automation and Pandas for data manipulation, this script scrapes dynamic data and seamlessly exports it to an Excel spreadsheet.

## Features
* **Asynchronous Execution:** Built with `asyncio` for fast and efficient scraping.
* **JavaScript Handling:** Uses Playwright to interact with DOM elements and wait for AJAX requests to load.
* **Excel Export:** Automatically processes the extracted data into a structured format and outputs an `.xlsx` file using Pandas.

## Prerequisites
Ensure you have Python 3.7+ installed. You will need to install the required Python packages and the Playwright Chromium browser binary.

## Installation

1. Clone or download the repository.
2. Install the required dependencies:
   ```bash
   pip install playwright pandas openpyxl
   ```
   *(Note: `openpyxl` is required by Pandas to write to Excel files).*
3. Install the Playwright Chromium browser:
   ```bash
   playwright install chromium
   ```

## Usage

Run the script from your terminal:

```bash
python scraper.py
```
*(Replace `scraper.py` with the actual name of your Python file).*

## Output
The script navigates to the target site, retrieves the dynamically loaded 2015 Oscar nominations data, and generates a file named **`oscars_2015_dynamic.xlsx`** in the same directory.
