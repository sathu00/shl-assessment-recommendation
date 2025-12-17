import requests
from bs4 import BeautifulSoup
import json
import time
from urllib.parse import urljoin

BASE_URL = "https://www.shl.com"

START_URLS = [
    "https://www.shl.com/products/product-catalog/",
    "https://www.shl.com/products/assessments/",
    "https://www.shl.com/products/assessments/cognitive-assessments/",
    "https://www.shl.com/products/assessments/personality-assessment/",
    "https://www.shl.com/products/assessments/skills-and-simulations/",
    "https://www.shl.com/products/assessments/job-focused-assessments/",
]

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def get_soup(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=10)
        if r.status_code != 200:
            return None
        return BeautifulSoup(r.text, "html.parser")
    except:
        return None

def collect_links():
    links = set()

    for base in START_URLS:
        print(f"🔍 Scanning base: {base}")
        soup = get_soup(base)
        if not soup:
            continue

        for a in soup.find_all("a", href=True):
            href = a["href"]
            if "/products/" in href and "assessment" in href:
                links.add(urljoin(BASE_URL, href))

    print(f"🔗 Initial links found: {len(links)}")

    # paginate catalog
    for start in range(0, 600, 12):
        page = f"https://www.shl.com/products/product-catalog/?start={start}&type=2"
        print(f"📄 Paginating: {page}")
        soup = get_soup(page)
        if not soup:
            break

        found = 0
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if "/product-catalog/view/" in href:
                links.add(urljoin(BASE_URL, href))
                found += 1

        if found == 0:
            break

        time.sleep(0.4)

    return list(links)

def parse_page(url):
    soup = get_soup(url)
    if not soup:
        return None

    def text(sel):
        el = soup.select_one(sel)
        return el.text.strip() if el else ""

    return {
        "url": url,
        "title": text("h1"),
        "description": text(".product-summary, .product-description"),
        "raw_text": soup.get_text(" ", strip=True)
    }

def main():
    links = collect_links()
    print(f"✅ TOTAL UNIQUE LINKS: {len(links)}")

    results = []
    for i, link in enumerate(links):
        print(f"[{i+1}/{len(links)}] Crawling {link}")
        data = parse_page(link)
        if data:
            results.append(data)
        time.sleep(0.4)

    with open("data/assessments_raw_full.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"🎉 DONE. Saved {len(results)} assessments")

if __name__ == "__main__":
    main()
