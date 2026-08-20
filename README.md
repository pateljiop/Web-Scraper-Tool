<div align="center">
  <img src="https://raw.githubusercontent.com/pateljiop/pateljiop/main/08_Banner_Cover.png" width="100%" alt="Hariom Builds — Code, Create, Automate" />
  <p><strong>Hariom Builds</strong> · Code • Create • Automate</p>
</div>

---

# 🕷️ Web Scraper & Data Utility Pipeline

A beginner-friendly Python web scraping project that fetches a **public webpage**, extracts useful headings and links, cleans the information into structured records, and exports the results to **CSV and JSON**.

The project is designed to demonstrate practical Python skills such as HTTP requests, HTML parsing, data transformation, file handling and command-line interfaces.

## ✨ Features

- 🌐 Fetch public webpages with `Requests`
- 🧩 Parse HTML using `BeautifulSoup`
- 🔎 Extract page titles, headings and links
- 🔗 Convert relative links into absolute URLs
- 🧹 Clean extracted text
- 📄 Export structured data to CSV
- 🗂️ Export structured data to JSON
- ⚠️ Request and runtime error handling
- 💻 Simple command-line interface
- 📁 Automatic output directory
- 🕒 Timestamped output files

## 🛠️ Technologies Used

- Python 3
- Requests
- BeautifulSoup4
- CSV
- JSON
- argparse
- pathlib

## 📂 Project Structure

```text
Web-Scraper-Tool/
│
├── scraper.py
├── requirements.txt
├── README.md
└── output/
```

The `output/` directory is created automatically when the scraper runs.

## 🚀 Setup

### 1. Clone the repository

```bash
git clone https://github.com/pateljiop/Web-Scraper-Tool.git
cd Web-Scraper-Tool
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the scraper

```bash
python scraper.py https://example.com
```

You can also specify an output directory:

```bash
python scraper.py https://example.com --output data
```

## 📊 Output

After a successful run, the program creates files similar to:

```text
output/
├── scraped_data_20260813_190500.csv
└── scraped_data_20260813_190500.json
```

Each record contains:

| Field | Description |
|---|---|
| `type` | `title`, `h1`, `h2`, `h3` or `link` |
| `text` | Extracted visible text |
| `url` | Absolute URL when the record is a link |
| `scraped_at` | Timestamp of extraction |

## 🔄 Pipeline

```text
Public URL
    ↓
Requests
    ↓
HTML Response
    ↓
BeautifulSoup
    ↓
Extract & Clean Data
    ↓
Structured Records
    ↓
CSV + JSON
```

## 🧪 Example

```bash
python scraper.py https://example.com
```

Example terminal output:

```text
Fetching: https://example.com
✓ Extracted 5 records
✓ CSV saved to:  output/scraped_data_20260813_190500.csv
✓ JSON saved to: output/scraped_data_20260813_190500.json
```

The exact number of records depends on the webpage being scraped.

## ⚠️ Responsible Scraping

This project is intended for **public webpages and learning purposes**.

Before scraping a website:

- Check its terms of service.
- Respect `robots.txt` and site policies.
- Avoid excessive request rates.
- Do not scrape private or restricted information.
- Do not bypass authentication, CAPTCHAs or access controls.

The scraper intentionally uses a single normal HTTP request per execution and does not attempt to bypass website protections.

## 🧠 What I Learned

This project helped me practice:

- HTTP requests in Python
- HTML parsing
- CSS/HTML element selection
- Data cleaning and normalization
- CSV and JSON file generation
- Command-line arguments
- Exception handling
- Working with URLs
- Organizing a small Python project

## 🔮 Future Improvements

- Pagination support
- Configurable CSS selectors
- Multiple-page crawling with rate limiting
- Pandas-based analysis
- Duplicate link detection
- Scheduled scraping
- Optional database storage
- Simple web dashboard

## 👨‍💻 Developer

**Hariom**

BCA Student | Python & Software Development

- GitHub: https://github.com/pateljiop
- LinkedIn: https://linkedin.com/in/pateljiop
- Portfolio: https://hariom-portfolio.pages.dev

## 📄 License

This project is created for learning and portfolio purposes.
