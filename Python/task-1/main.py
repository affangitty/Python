from db import init_db, get_all_products
from scraper import run_scraper
from compare import compare_prices, save_report

init_db()

old_data = get_all_products()
new_products = run_scraper()

new_data = {p["id"]: p for p in new_products}

changes = compare_prices(old_data, new_data)
save_report(changes)