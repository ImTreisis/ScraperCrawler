
# Scrawper -Scraper Crawler , -Treisis Scrape

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB)
![Interface](https://img.shields.io/badge/interface-CLI-purple)

A modular Python web crawler and scraper featuring automated link discovery, CSS selector extraction, JSON exports.

## Preview

![Treisis Scrape CLI](Images/Preview.png)

## Features

- Automated website crawling
- Internal link discovery
- CSS selector-based extraction
- Full-page HTML and text extraction
- Dedicated LiveScore scraping module
- JSON data exports
- Interactive cyberpunk CLI
- Command-line arguments using argparse
- Configurable request delays and timeouts

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Launch the interactive menu:

```bash
python main.py
```

Display available commands:

```bash
python main.py --help
```

## Available Commands

| Command | Description |
|---|---|
| `crawl` | Discover website pages |
| `extract` | Extract website content |
| `discover` | Discover LiveScore pages |
| `scrape` | Extract football match data |
| `watch` | Periodically refresh match data |

## Examples

Crawl a website:

```bash
python main.py crawl https://example.com --max-pages 50
```

Extract HTML elements:

```bash
python main.py extract --url https://example.com --selector h1
```

## Technologies

- Python
- Requests
- BeautifulSoup4
- Argparse
- JSON

## Disclaimer

This project is intended for educational purposes. Only scrape websites where you have permission and respect their terms of use and rate limits.
