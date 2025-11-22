from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        page=browser.new_page()
        page.goto("http://books.toscrape.com")
        print("Page Title is :",page.title())
        browser.close()

if __name__=="__main__":
    run()
