import requests
from bs4 import BeautifulSoup
import time
from config import BASE_URL, HEADERS, DELAY
from db import save_products


def clean_price(text):
    # Remove currency symbols safely
    text = text.replace("£", "").replace("Â", "").strip()
    return float(text)


def fetch_page(page):
    url = BASE_URL.format(page)

    try:
        res = requests.get(url, headers=HEADERS)
        res.raise_for_status()
    except Exception as e:
        print(f"[ERROR] Page {page} failed:", e)
        return []

    soup = BeautifulSoup(res.text, "lxml")

    products = []
    items = soup.select("article.product_pod")

    for item in items:
        try:
            name = item.h3.a["title"]
            price_text = item.select_one(".price_color").text
            price = clean_price(price_text)

            pid = name  # simple unique id

            products.append({
                "id": pid,
                "name": name,
                "price": price
            })

        except Exception as e:
            print("Parse error:", e)

    print(f"[INFO] Page {page} — {len(products)} products extracted")
    return products


def run_scraper(total_pages=5):
    all_products = []

    print("[START] Scraper started")

    for page in range(1, total_pages + 1):
        products = fetch_page(page)
        all_products.extend(products)
        time.sleep(DELAY)

    save_products(all_products)

    print(f"[DONE] Total: {len(all_products)} products saved")
    return all_products


if __name__ == "__main__":
    run_scraper()