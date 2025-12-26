from playwright.sync_api import sync_playwright
import os
from datetime import datetime

def take_page_screenshots(base_url, pages, output_dir="playwrite-screenshots"):
    os.makedirs(output_dir, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for path in pages:
            url = f"{base_url.rstrip('/')}/{path.lstrip('/')}"
            page.goto(url, timeout=60000)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{output_dir}/{path.strip('/').replace('/', '_')}_{timestamp}.png"
            page.screenshot(path=filename, full_page=True)
            print(f"✅ Screenshot saved: {filename}")

        browser.close()


# Example usage
base_url = "https://supportjoy.ai"
pages = ["/", "/pricing", "/features"]

take_page_screenshots(base_url, pages)
