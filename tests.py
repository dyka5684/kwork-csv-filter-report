import main

def test_filter():
    rows = [
        {"name": "A", "price": 50.0, "quantity": 1},
        {"name": "B", "price": 150.0, "quantity": 2},
        {"name": "C", "price": 200.0, "quantity": 1},
    ]
    filtered = main.filter_products(rows, 100.0)
    assert len(filtered) == 2
    assert all(r["price"] > 100.0 for r in filtered)
    print("[PASS] test_filter")

def test_report():
    rows = [
        {"name": "B", "price": 150.0, "quantity": 2},
        {"name": "C", "price": 200.0, "quantity": 1},
    ]
    summary = main.build_report(rows)
    assert summary["count"] == 2
    assert summary["total_value"] == 500.0
    assert summary["avg_price"] == 175.0
    print("[PASS] test_report")

def test_empty():
    summary = main.build_report([])
    assert summary["count"] == 0
    assert summary["total_value"] == 0
    assert summary["avg_price"] == 0
    print("[PASS] test_empty")

if __name__ == "__main__":
    test_filter()
    test_report()
    test_empty()
    print("\nAll tests passed.")
