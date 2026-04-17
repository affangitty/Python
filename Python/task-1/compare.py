import pandas as pd
from db import get_all_products
from datetime import datetime
import os

def compare_prices(old_data, new_data):
    changes = []

    for pid, new in new_data.items():
        if pid in old_data:
            old_price = old_data[pid]["price"]
            new_price = new["price"]

            if old_price != new_price:
                change = ((new_price - old_price) / old_price) * 100

                changes.append({
                    "Product": new["name"],
                    "Old Price": old_price,
                    "New Price": new_price,
                    "Change %": round(change, 2)
                })

    return changes


def save_report(changes):
    if not changes:
        print("No price changes.")
        return

    df = pd.DataFrame(changes)

    os.makedirs("reports", exist_ok=True)
    filename = f"reports/{datetime.now().date()}.csv"

    df.to_csv(filename, index=False)

    print("\n=== Price Change Report ===")
    print(df)
    print(f"\nReport saved to {filename}")