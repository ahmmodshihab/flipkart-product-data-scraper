# 🛒 Flipkart E-Commerce Scraper

A production-ready web scraper built with Python and Playwright that extracts laptop data from Flipkart and saves it to CSV and Excel formats.In this project, I implemented a clean, modular coding structure to enhance efficiency, scalability, and ensure seamless performance.
---

## 📁 Project Structure

```
e-commerce project/
├── main.py                 # Entry point
├── test_run.py             # Quick test script
├── requirements.txt        # Dependencies
├── logs/                   # Auto-generated log files
├── output/                 # Scraped data output
│   ├── products.csv
│   └── products.xlsx
└── src/
    ├── __init__.py
    ├── config.py           # All settings
    ├── scraper.py          # Core scraping logic
    ├── parser.py           # Data extraction
    ├── storage.py          # CSV & Excel saving
    ├── logger.py           # Logging setup
    └── exception.py        # Custom error handling
```

---

## 📦 Data Collected

| Field | Example | Type |
|-------|---------|------|
| title | ASUS VivoBook 15 Intel Core i5 | string |
| price | 52990.0 | float |
| rating | 4.5 | float |
| num_reviews | 18681 | int |
| discount(%) | 28.0 | float |
| link | https://www.flipkart.com/... | string |

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/ahmmodshihab/flipkart-product-data-scraper.git
cd flipkart-product-data-scraper
```

### 2. Create virtual environment
```bash
python -m venv e_env

# Windows
e_env\Scripts\activate

# Mac/Linux
source e_env/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Playwright browser
```bash
playwright install chromium
```

---

## 🚀 Usage

### Run the full scraper
```bash
python main.py
```

### Quick test (4 pages)
```bash
python test_run.py
```

---

## 🔧 Configuration

Edit `src/config.py` to customize:

```python
CONFIG = {
    "search_query": "laptops",    # Change search term
    "max_page_number": 10,        # Number of pages to scrape
    "headless": True,             # False = see the browser
    "min_delay": 1.5,             # Min delay between pages
    "max_delay": 3.0,             # Max delay between pages
}
```

---

## 📊 Output

### CSV — `output/products.csv`
Raw data, easy to open in Excel or Google Sheets.

### Excel — `output/products.xlsx`
Formatted with:
- ✅ Auto-sized columns
- ✅ Frozen header row
- ✅ Ready to filter and sort

### sample output
![Output Screenshot](sample_output/sample.png)

### Logs — `logs/scraper_YYYY_MM_DD_HH_MM.log`
```
[2026-05-14 12:27:11] src.scraper - INFO - Browser launched successfully.
[2026-05-14 12:27:12] src.scraper - INFO - Page 1: 24 products found
[2026-05-14 12:27:42] src.scraper - INFO - Total scraped: 240 products
```

---

## 🛡️ Features

- **Stealth mode** — bypasses basic bot detection
- **Resource blocking** — blocks images, CSS, fonts for faster scraping
- **Random delays** — human-like behavior between requests
- **Login popup handling** — auto-closes Flipkart login modal
- **Error handling** — custom exceptions with file name and line number
- **Logging** — saves full run log to file

---

## 📋 Requirements

```
playwright
playwright-stealth
pandas
openpyxl
```

---

## ⚠️ Disclaimer

This scraper is built for **educational purposes only**.
Always check a website's `robots.txt` and Terms of Service before scraping.

```
https://www.flipkart.com/robots.txt
```

---

## 👤 Author

**Ashfiq Ahmmod Shihab**
- Email: ashfiqahmmod@gmail.com

---

## 📄 License

MIT License — free to use and modify.
