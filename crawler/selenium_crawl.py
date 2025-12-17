import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import json
import time

BASE_URL = "https://www.shl.com"
CATALOG_URL = "https://www.shl.com/products/product-catalog/"
OUTPUT_PATH = "data/assessments_377.json"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def crawl_all_pages():
    start = 0
    step = 12
    collected = set()

    while True:
        url = f"{CATALOG_URL}?start={start}"
        print(f"Crawling: {url}")

        res = requests.get(url, headers=HEADERS, timeout=15)
        if res.status_code != 200:
            break

        soup = BeautifulSoup(res.text, "html.parser")

        links = soup.select("a[href*='/product-catalog/view/']")
        if not links:
            break

        new_links = 0
        for a in links:
            href = a.get("href")
            full = urljoin(BASE_URL, href)

            # ❌ exclude pre-packaged job solutions
            if "job" in full.lower():
                continue

            if full not in collected:
                collected.add(full)
                new_links += 1

        print(f"Collected so far: {len(collected)}")

        if new_links == 0:
            break

        start += step
        time.sleep(1.5)

    print(f"✅ Total assessments collected: {len(collected)}")

    data = [{
        "assessment_name": link.split("/view/")[-1].replace("-", " ").title(),
        "url": link
    } for link in collected]

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    crawl_all_pages()
