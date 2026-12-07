# Web Scraper for Quotes

## About
This project is a Python-based web scraper that collects quotes, author names, and tags from [Quotes to Scrape](https://quotes.toscrape.com/). It extracts data from web pages and saves the results in JSON and text formats.

## Features
- Collects quotes, authors, and tags from web pages.
- Automatically navigates through multiple pages.
- Handles HTTP request errors.
- Saves the collected data in `quotes.json` and `quotes.txt`.
- Displays the total number of quotes collected.
- Finds the most frequently appearing author and the most common tag.
- Uses a short delay between page requests.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON

## Requirements
Install the required libraries using:

```bash
pip install requests beautifulsoup4
```

## How to Run
1. Download or clone this repository.
2. Install the required libraries.
3. Run the Python file:

```bash
python scraper.py
```

4. The program will collect the quotes and display a summary.
5. Check `quotes.json` and `quotes.txt` for the saved results.

## Output Files
- `quotes.json` – stores the collected quotes as structured JSON data.
- `quotes.txt` – stores the quotes, authors, and tags in readable text format.

## Data Source
The project uses [Quotes to Scrape](https://quotes.toscrape.com/), a practice website designed for learning web scraping.

## Responsible Scraping
- Uses a timeout for HTTP requests.
- Waits one second between page requests.
- Collects only publicly available practice data.
- Handles request errors instead of repeatedly retrying failed requests.

## Learning Outcomes
- Sending HTTP requests using Python.
- Extracting information from HTML using BeautifulSoup.
- Navigating multiple web pages.
- Saving data in JSON and text files.
- Working with counters to summarize collected data.

## Author
Created as part of InternCircle Project 04 – Python Programming.

## License
This project is intended for educational purposes.