#!/usr/bin/env python3
"""
Web Scraper & Data Utility Pipeline
-----------------------------------
Fetches a public web page, extracts useful text/link data,
cleans the results, and exports them to CSV and JSON.

Author: Hariom Patel
"""

import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


DEFAULT_OUTPUT = Path("output")
USER_AGENT = "Mozilla/5.0 (compatible; BeginnerWebScraper/1.0)"


def fetch_page(url: str) -> str:
    """Download HTML from a public webpage."""
    response = requests.get(
        url,
        headers={"User-Agent": USER_AGENT},
        timeout=15,
    )
    response.raise_for_status()
    return response.text


def extract_data(html: str, base_url: str) -> list[dict]:
    """Extract page title, headings and links into structured records."""
    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.get_text(" ", strip=True) if soup.title else "Untitled Page"
    records = []

    for heading in soup.find_all(["h1", "h2", "h3"]):
        text = heading.get_text(" ", strip=True)
        if text:
            records.append(
                {
                    "type": heading.name,
                    "text": text,
                    "url": "",
                    "scraped_at": datetime.now().isoformat(timespec="seconds"),
                }
            )

    for link in soup.find_all("a", href=True):
        text = link.get_text(" ", strip=True)
        href = urljoin(base_url, link["href"].strip())

        if text:
            records.append(
                {
                    "type": "link",
                    "text": text,
                    "url": href,
                    "scraped_at": datetime.now().isoformat(timespec="seconds"),
                }
            )

    # Add page title as a useful metadata record.
    records.insert(
        0,
        {
            "type": "title",
            "text": title,
            "url": base_url,
            "scraped_at": datetime.now().isoformat(timespec="seconds"),
        },
    )

    return records


def save_csv(records: list[dict], path: Path) -> None:
    """Save structured records as CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["type", "text", "url", "scraped_at"],
        )
        writer.writeheader()
        writer.writerows(records)


def save_json(records: list[dict], path: Path) -> None:
    """Save structured records as JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)


def run(url: str, output_dir: Path) -> None:
    """Run the complete scraping and export pipeline."""
    print(f"\nFetching: {url}")

    try:
        html = fetch_page(url)
        records = extract_data(html, url)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_path = output_dir / f"scraped_data_{timestamp}.csv"
        json_path = output_dir / f"scraped_data_{timestamp}.json"

        save_csv(records, csv_path)
        save_json(records, json_path)

        print(f"✓ Extracted {len(records)} records")
        print(f"✓ CSV saved to:  {csv_path}")
        print(f"✓ JSON saved to: {json_path}")

    except requests.RequestException as error:
        print(f"✗ Request failed: {error}")
        sys.exit(1)
    except Exception as error:
        print(f"✗ Scraping failed: {error}")
        sys.exit(1)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Scrape public webpage headings and links into CSV/JSON."
    )
    parser.add_argument(
        "url",
        help="Public webpage URL to scrape",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=str(DEFAULT_OUTPUT),
        help="Output directory (default: output)",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    run(args.url, Path(args.output))
