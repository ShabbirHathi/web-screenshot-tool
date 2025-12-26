from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os
from datetime import datetime

def take_screenshots(base_url, pages, output_dir="selenium-screenshots"):
    os.makedirs(output_dir, exist_ok=True)
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    driver = webdriver.Chrome(options=chrome_options)

    for path in pages:
        url = f"{base_url.rstrip('/')}/{path.lstrip('/')}"
        driver.get(url)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{output_dir}/{path.strip('/').replace('/', '_')}_{timestamp}.png"
        driver.save_screenshot(filename)
        print(f"✅ Screenshot saved: {filename}")

    driver.quit()

# Example usage
take_screenshots("https://supportjoy.ai", ["/", "/pricing", "/features"])
