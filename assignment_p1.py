from collections import Counter

ORDERS = [
{"order_id": "O1", "product": "Wireless Mouse", "category": "electronics", "qty": 3,
"unit_price": 20.0},
{"order_id": "O2", "product": "wireless mouse", "category": "Electronics", "qty": 2,
"unit_price": 20.0},
{"order_id": "O3", "product": "Yoga Mat", "category": "", "qty": 5, "unit_price": 15.0},
{"order_id": "O4", "product": "Desk Lamp", "category": "Home", "qty": 1, "unit_price":
25.0},
{"order_id": "O5", "product": "Yoga Mat", "category": "Fitness", "qty": 2, "unit_price":
15.0}
]

def clean_orders(orders):
    rows = []
    cats = {}
    for o in orders:
        r = dict(o)
        r["product"] = o["product"].strip().title()
        r["category"] = o["category"].strip().title()
        if r["category"]:
            cats[r["product"]] = r["category"]
        rows.append(r)

    for r in rows:
        if not r["category"]:
            r["category"] = cats.get(r["product"], "Unknown")
    return rows

def get_revenue(rows):
    rev = Counter()
    for r in rows:
        if r["unit_price"] is not None:
            rev[r["category"]] += r["qty"] * r["unit_price"]
    return rev

def top_products(rows, n=2):
    qty = Counter()
    for r in rows:
        qty[r["product"]] += r["qty"]
    return qty.most_common(n)

if __name__ == "__main__":
    print("Orders before cleaning:")
    for o in ORDERS:
        print(o)

    rows = clean_orders(ORDERS)

    print()
    print("Cleaned orders:")
    for r in rows:
        print(r)

    print()
    print("Revenue per category:")
    for cat, total in get_revenue(rows).items():
        print(cat, "-", total)
    for r in rows:
        if r["unit_price"] is None:
            print(r["category"], "- price missing for", r["order_id"])

    print()
    print("Top 2 products:")
    for name, q in top_products(rows):
        print(name, "-", q)