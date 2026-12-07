import requests
from bs4 import BeautifulSoup
import json
import time
from collections import Counter
from urllib.parse import urljoin

url = "https://quotes.toscrape.com/"
headers = {"User-Agent": "Mozilla/5.0"}
quotes = []

while url:
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print("Error:", e)
        break

    soup = BeautifulSoup(response.text, "html.parser")

    for item in soup.select("div.quote"):
        text = item.select_one("span.text")
        author = item.select_one("small.author")

        if text and author:
            quotes.append({
                "text": text.get_text(strip=True),
                "author": author.get_text(strip=True),
                "tags": [tag.get_text(strip=True) for tag in item.select("a.tag")]
            })

    next_page = soup.select_one("li.next a")

    if next_page:
        url = urljoin(url, next_page.get("href"))
        time.sleep(1)
    else:
        url = None

if quotes:
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=2, ensure_ascii=False)

    with open("quotes.txt", "w", encoding="utf-8") as file:
        for i, quote in enumerate(quotes, 1):
            file.write(f"Quote {i}: {quote['text']}\n")
            file.write(f"Author: {quote['author']}\n")
            file.write(f"Tags: {', '.join(quote['tags'])}\n\n")

    authors = Counter(q["author"] for q in quotes)
    tags = Counter(tag for q in quotes for tag in q["tags"])

    print("Total quotes collected:", len(quotes))
    print("Most quoted author:", authors.most_common(1)[0][0])

    if tags:
        print("Most common tag:", tags.most_common(1)[0][0])

    print("Quotes saved to quotes.json and quotes.txt")
else:
    print("No quotes collected. Check your internet connection.")