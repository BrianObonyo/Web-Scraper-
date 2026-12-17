# Web-Scraper-

A Python web scraping toolkit using Playwright and Selenium for browser automation, dynamic page retrieval, and structured content extraction.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-Browser_Automation-2EAD33?logo=playwright&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-43B02A?logo=selenium&logoColor=white)

## Overview

Web-Scraper- provides two browser automation engines behind a shared workflow. It retrieves rendered page content, extracts basic page metadata and links, normalizes the extracted text, and exports the results to JSON or CSV.

## Features

- Select Playwright or Selenium as the browser automation engine.
- Retrieve rendered HTML from a target page.
- Extract page title, meta description, text, and links.
- Normalize extracted text.
- Export results to JSON, CSV, or both.
- Run basic extraction and processing tests.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Playwright | Browser automation |
| Selenium | WebDriver automation |
| BeautifulSoup4 | HTML parsing |
| Pandas | CSV export |
| Pytest | Automated tests |
| python-dotenv | Environment configuration |

## Project Structure

```text
Web-Scraper-/
├── scraper/
│   ├── engines/
│   │   ├── base.py
│   │   ├── playwright_engine.py
│   │   └── selenium_engine.py
│   ├── extraction/
│   │   └── parser.py
│   ├── processing/
│   │   └── cleaner.py
│   ├── storage/
│   │   └── exporter.py
│   ├── config.py
│   └── main.py
├── tests/
│   └── test_parser.py
├── output/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- Git
- pip
- Google Chrome for the default Selenium configuration

### 1. Clone the repository

```bash
git clone https://github.com/BrianObonyo/Web-Scraper-.git
cd Web-Scraper-
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Install Playwright browsers

```bash
playwright install chromium
```

Selenium uses Selenium Manager to manage the Chrome driver in supported environments.

## Usage

Run the scraper with Playwright:

```bash
python -m scraper.main --url https://example.com --engine playwright
```

Run the scraper with Selenium:

```bash
python -m scraper.main --url https://example.com --engine selenium
```

Choose an output format:

```bash
python -m scraper.main --url https://example.com --engine playwright --format json
```

Available formats:

- `json`
- `csv`
- `both` (default)

The generated files are saved in the `output/` directory.

### Configuration

Copy `.env.example` to `.env` to configure default settings:

```env
SCRAPER_ENGINE=playwright
HEADLESS=true
PAGE_TIMEOUT=30000
TARGET_URL=https://example.com
```

Command-line arguments can override the default target URL and engine.

## Testing

Run the test suite from the project root:

```bash
pytest
```

The tests cover HTML extraction and text normalization without requiring a live website or browser.

## Responsible Use

- Respect website terms of service and applicable `robots.txt` directives.
- Follow published rate limits and avoid excessive requests.
- Do not bypass authentication, access controls, or other technical restrictions.
- Do not collect private or sensitive information without appropriate authorization.
- Ensure collected data is handled in accordance with applicable privacy laws.

## Roadmap

- [ ] Add configurable CSS selectors.
- [ ] Add pagination support.
- [ ] Add configurable wait conditions.
- [ ] Improve retry and timeout handling.
- [ ] Add structured logging.
- [ ] Add more comprehensive browser integration tests.
- [ ] Add optional database storage.
- [ ] Support additional export formats.

## License

No license has been specified yet.
