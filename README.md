# Web Screenshot Tool

A Python utility for capturing full-page screenshots of websites using two different automation frameworks: **Playwright** and **Selenium**. This tool allows you to batch capture screenshots of multiple web pages with automatic timestamping.

## Features

- 📸 Capture full-page screenshots of multiple web pages
- 🎯 Support for both Playwright and Selenium frameworks
- ⏰ Automatic timestamping for each screenshot
- 📁 Organized output directories for each tool
- 🚀 Easy-to-use Python functions
- 🔧 Configurable base URL and page paths

## Prerequisites

- Python 3.10 or higher
- Chrome/Chromium browser installed
- For Playwright: Playwright library and browser binaries
- For Selenium: Selenium library and ChromeDriver

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd screenshot
```

2. Install required dependencies:

For Playwright:
```bash
pip install playwright
playwright install chromium
```

For Selenium:
```bash
pip install selenium
```

Or install both:
```bash
pip install playwright selenium
playwright install chromium
```

## Usage

### Using Playwright (`playwrite.py`)

```python
from playwrite import take_page_screenshots

base_url = "https://example.com"
pages = ["/", "/about", "/contact"]

take_page_screenshots(base_url, pages)
```

Screenshots will be saved to the `playwrite-screenshots/` directory.

### Using Selenium (`selenium.py`)

```python
from selenium import take_screenshots

take_screenshots("https://example.com", ["/", "/about", "/contact"])
```

Screenshots will be saved to the `selenium-screenshots/` directory.

### Custom Output Directory

You can specify a custom output directory:

```python
# Playwright
take_page_screenshots(base_url, pages, output_dir="custom-folder")

# Selenium
take_screenshots(base_url, pages, output_dir="custom-folder")
```

## File Structure

```
screenshot/
├── playwrite.py              # Playwright screenshot script
├── selenium.py               # Selenium screenshot script
├── playwrite-screenshots/    # Playwright screenshot output directory
├── selenium-screenshots/     # Selenium screenshot output directory
└── README.md                 # This file
```

## Screenshot Naming Convention

Screenshots are automatically named using the following format:
```
{page_path}_{timestamp}.png
```

Where:
- `page_path` is the URL path with slashes replaced by underscores
- `timestamp` is in the format `YYYYMMDD_HHMMSS`

Example: `pricing_20251105_202011.png`

## Example

The scripts include example usage for `https://supportjoy.ai`:

```python
# playwrite.py
base_url = "https://supportjoy.ai"
pages = ["/", "/pricing", "/features"]
take_page_screenshots(base_url, pages)

# selenium.py
take_screenshots("https://supportjoy.ai", ["/", "/pricing", "/features"])
```

## Differences Between Playwright and Selenium

- **Playwright**: Modern, faster, better at handling modern web apps, includes built-in browser binaries
- **Selenium**: More established, requires separate ChromeDriver installation, widely used in industry

Both tools produce similar results, but Playwright is generally recommended for new projects due to its performance and ease of setup.

## Requirements

- `playwright` - For Playwright-based screenshots
- `selenium` - For Selenium-based screenshots

## Notes

- Screenshots are captured in headless mode (no browser window opens)
- Full-page screenshots are captured (entire scrollable content)
- The tool automatically creates output directories if they don't exist
- Default timeout for page loading is 60 seconds (Playwright only)

## License

This project is open source and available for use.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

