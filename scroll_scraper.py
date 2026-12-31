import csv
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/scroll")
    page.wait_for_selector("div.quote")

    while True:
        previous_count = page.locator("div.quote").count()
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

        try:
            page.wait_for_function(
            "prev => document.querySelectorAll('div.quote').length > prev",
            arg=previous_count,
            timeout=5000
            )
            new_count = page.locator("div.quote").count()
            print(f"loaded: {new_count} quotes")

        except PlaywrightTimeoutError:
            print("Reached The ENd OF The Page")
            break

    quotes = page.locator("div.quote")
    all_quotes = []

    for i in range(quotes.count()):
        card = quotes.nth(i)
        all_quotes.append({
            "text": card.locator("span.text").inner_text(),
            "author": card.locator("small.author").inner_text(),
            "tags": ", ".join(card.locator("a.tag").all_inner_texts()),
        })
    browser.close()

with open ("quotes_scroll.csv",'w',newline="",encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file,fieldnames=["text","author","tags"])
    writer.writeheader
    writer.writerows(all_quotes)

print(f"Done! Total saved: {len(all_quotes)}")