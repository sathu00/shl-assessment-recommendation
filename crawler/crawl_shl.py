import requests
from bs4 import BeautifulSoup
import json
import time
from urllib.parse import urljoin

BASE_URL = "https://www.shl.com"
LISTING_URL = "https://www.shl.com/products/product-catalog/"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def get_soup(url):
    r = requests.get(url, headers=HEADERS)
    if r.status_code != 200:
        return None
    return BeautifulSoup(r.text, "html.parser")

def extract_assessment_links():
    links = set()

    for start in range(0, 500, 12):
        page = f"{LISTING_URL}?start={start}&type=2"
        print(f"📄 Scanning listing: {page}")

        soup = get_soup(page)
        if not soup:
            break

        cards = soup.select("a[href*='/products/product-catalog/view/']")
        if not cards:
            break

        for card in cards:
            links.add(urljoin(BASE_URL, card["href"]))

        time.sleep(1)

    return list(links)

def parse_assessment_page(url):
    soup = get_soup(url)
    if not soup:
        return None

    def safe_text(selector):
        el = soup.select_one(selector)
        return el.text.strip() if el else ""

    return {
        "name": safe_text("h1"),
        "url": url,
        "description": safe_text("meta[name='description']")
    }

def main():
    print("🔍 Collecting ALL individual assessment links...")
    links = extract_assessment_links()
    print(f"✅ Found {len(links)} assessment URLs")

    assessments = []

    for i, link in enumerate(links):
        print(f"[{i+1}/{len(links)}] Crawling {link}")
        data = parse_assessment_page(link)
        if data:
            assessments.append(data)
        time.sleep(0.5)

    with open("data/assessments_raw.json", "w", encoding="utf-8") as f:
        json.dump(assessments, f, indent=2, ensure_ascii=False)

    print(f"🎉 DONE. Saved {len(assessments)} assessments")

if __name__ == "__main__":
    main()

