import csv
import sys
import os

INPUT_FILE = "products.csv"
OUTPUT_FILE = "report.csv"
MIN_PRICE = 100.0

def read_products(filename):
    rows = []
    with open(filename, mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                row["price"] = float(row["price"])
                row["quantity"] = int(row["quantity"])
                rows.append(row)
            except (ValueError, KeyError):
                print(f"[WARN] Skipping invalid row: {row}")
    return rows

def filter_products(rows, min_price):
    return [r for r in rows if r["price"] > min_price]

def build_report(rows):
    total_value = sum(r["price"] * r["quantity"] for r in rows)
    avg_price = sum(r["price"] for r in rows) / len(rows) if rows else 0
    return {
        "count": len(rows),
        "total_value": round(total_value, 2),
        "avg_price": round(avg_price, 2)
    }

def save_report(rows, summary, filename):
    with open(filename, mode="w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "price", "quantity", "total"])
        for r in rows:
            writer.writerow([r["name"], r["price"], r["quantity"], r["price"] * r["quantity"]])
        writer.writerow([])
        writer.writerow(["SUMMARY"])
        writer.writerow(["count", summary["count"]])
        writer.writerow(["total_value", summary["total_value"]])
        writer.writerow(["avg_price", summary["avg_price"]])

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"[ERROR] File not found: {INPUT_FILE}")
        sys.exit(1)

    print(f"=== CSV Filter & Report (price > {MIN_PRICE}) ===")
    rows = read_products(INPUT_FILE)
    filtered = filter_products(rows, MIN_PRICE)
    summary = build_report(filtered)
    save_report(filtered, summary, OUTPUT_FILE)

    print(f"Input rows: {len(rows)}")
    print(f"Filtered rows: {summary['count']}")
    print(f"Total value: {summary['total_value']}")
    print(f"Average price: {summary['avg_price']}")
    print(f"Report saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()