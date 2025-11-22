from flask import Flask, jsonify
from playwright.sync_api import sync_playwright

app = Flask(__name__)

@app.route("/scrape-title")
def scrape_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://books.toscrape.com")
        title = page.title()
        browser.close()
    return jsonify({"title": title})

if __name__ == "__main__":
    app.run()
