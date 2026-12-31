import csv 
from playwright.sync_api import sync_playwright

all_quotes = []
page_num = 1

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/js/")

    while True:
        page.wait_for_selector('div.quote')
        quotes = page.locator("div.quote")
        count = quotes.count()

        for i in range(count):
            card = quotes.nth(i)
            text = card.locator("span.text").inner_text()
            author = card.locator("small.author").inner_text()
            tags = card.locator("a.tag").all_inner_texts()

            all_quotes.append({
                "text": text,
                "author": author,
                "tags": ", ".join(tags),
                "page": page_num,
            })

        print(f"page{page_num}: scraped {count} quotes")

        next_btn =page.locator('li.next a')
        if next_btn.count()==0:
            break

        old_url = page.url
        next_btn.click()
        page.wait_for_url(lambda url:url!=old_url)
        page_num+=1

    browser.close()

with open ("quotes_js.csv","w",newline="",encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file,fieldnames=["text", "author", "tags", "page"])
    writer.writeheader()
    writer.writerows(all_quotes)

print(f"Done Total quotes saved: {len(all_quotes)}")