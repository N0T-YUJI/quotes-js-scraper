# Quotes JS Scraper (Playwright + Excel Report)

A practical web scraping project built with **Python**, **Playwright**, and **openpyxl** to extract JavaScript-rendered quotes from [Quotes to Scrape](https://quotes.toscrape.com/js/), including both **pagination** and **infinite scroll** examples, and generate a formatted Excel report with dynamic summary formulas.

## Features
- Scrapes JavaScript-rendered pages using Playwright (`headless=True`).
- Supports **Next-button pagination** (`scraper.py`) and **infinite scroll** with timeout handling (`scroll_scraper.py`).
- Exports clean UTF-8 CSV output (`quotes_js.csv`) for Excel compatibility.
- Generates a formatted multi-sheet Excel workbook (`quotes.xlsx`) with:
  - `Quotes` sheet: bold headers, auto-filters, and adjusted column widths.
  - `Summary` sheet: dynamic Excel formulas (`COUNTA`, `MAX`, `COUNTIF`) for total quotes, total pages, unique authors, and Top 5 authors.

## Tech Stack
- Python 3
- Playwright (`sync_api`)
- openpyxl
- csv & `collections.Counter`

## Project Structure
- `scraper.py` — Multi-page JS scraper (saves `quotes_js.csv`).
- `scroll_scraper.py` — Infinite scroll scraper using `wait_for_function` and `TimeoutError` handling (saves `quotes_scroll.csv`).
- `make_excel.py` — Converts `quotes_js.csv` into `quotes.xlsx` with summary formulas.
- `quotes_js.csv` & `quotes.xlsx` — Sample output files.

## How to Run
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
playwright install chromium

python scraper.py
python make_excel.py
# Optional (infinite scroll version):
python scroll_scraper.py
```