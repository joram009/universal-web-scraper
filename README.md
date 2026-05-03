# Universal Web Scraper 🌐

A configurable Python web scraper that extracts product names, 
prices and links from any website and delivers clean organized 
data in Excel or CSV format.

## Features
- Scrapes any website automatically
- Automatic Playwright fallback for JavaScript sites
- Extracts product names, prices and links
- Delivers clean Excel and CSV output
- Dynamic URL handling works for any site

## Installation
pip install -r requirements.txt
playwright install

## Usage
python fetcher.py

## Project Structure
- fetcher.py - Main scraping logic with Playwright fallback
- exporter.py - Pandas Excel and CSV export
- scraper.py - Argparse CLI interface

## Technologies Used
- Python
- BeautifulSoup
- Playwright
- Pandas
- Requests

## Author
Joram Onsoti
Nairobi, Kenya
github.com/joram009
