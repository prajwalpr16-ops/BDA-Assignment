import csv, json, os
from pathlib import Path

HERE = Path(__file__).resolve().parent
files = {
    "Structured (CSV)": HERE / "input/customer_details.csv",
    "Semi-Structured (JSON)": HERE / "input/transaction_records.json",
    "Unstructured (TXT)": HERE / "input/product_reviews.txt",
}
for category, path in files.items():
    if not path.exists():
        raise FileNotFoundError(f"Missing input: {path}")
    size = path.stat().st_size
    print(f"{category:24s}: {size} bytes ({size / 1024:.4f} KB)")

with (HERE / "input/customer_details.csv").open(newline="", encoding="utf-8") as f:
    customers = list(csv.DictReader(f))
print("CSV Columns:", list(customers[0].keys()), "| Rows:", len(customers))

with (HERE / "input/transaction_records.json").open(encoding="utf-8") as f:
    txns = json.load(f)
print("JSON Records:", len(txns))

with (HERE / "input/product_reviews.txt").open(encoding="utf-8") as f:
    reviews = f.read().splitlines()
print("Text Review Lines:", len(reviews))
