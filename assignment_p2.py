from assignment_p1 import ORDERS, clean_orders

REVIEWS = [
    {"text": "Works fine but the battery died in a week.", "ref": "mixed", "llm": "positive"},
    {"text": "Exactly what I needed, five stars!", "ref": "positive", "llm": "positive"},
    {"text": "Arrived broken, waste of money.", "ref": "negative", "llm": "negative"},
    {"text": "It's okay, nothing special.", "ref": "neutral", "llm": "positive"},
]

NOTES = {
    "Works fine but the battery died in a week.":
        "Wrong. It has a good and a bad point, so mixed fits. Negative is arguable, positive is not.",
    "It's okay, nothing special.":
        "Borderline. 'Okay' is slightly positive, 'nothing special' slightly negative, so neutral fits best.",
}

LABELS = {
    "purchased": ("Customer", "Product"),
    "belongsTo": ("Product", "Category"),
    "wrote": ("Customer", "Review"),
    "hasSentiment": ("Review", "Sentiment"),
}

def get_accuracy(reviews):
    correct = 0
    for r in reviews:
        if r["ref"] == r["llm"]:
            correct += 1
    return correct / len(reviews)

def build_graph(orders, reviews):
    edges = set()
    for o in orders:
        edges.add((o["product"], "belongsTo", o["category"]))
        if "customer" in o:
            edges.add((o["customer"], "purchased", o["product"]))
    for r in reviews:
        edges.add((r["text"], "hasSentiment", r["ref"]))
        if "customer" in r:
            edges.add((r["customer"], "wrote", r["text"]))
    return edges

def find_products(edges):
    bad = set()
    for a, rel, b in edges:
        if rel == "hasSentiment" and b == "negative":
            bad.add(a)

    custs = set()
    for a, rel, b in edges:
        if rel == "wrote" and b in bad:
            custs.add(a)

    prods = set()
    for a, rel, b in edges:
        if rel == "purchased" and a in custs:
            prods.add(b)
    return sorted(prods)

def show_edge(a, rel, b):
    x, y = LABELS[rel]
    return f'(:{x} {{name: "{a}"}})-[:{rel}]->(:{y} {{name: "{b}"}})'

if __name__ == "__main__":
    print("Sentiment labels:")
    for r in REVIEWS:
        res = "correct" if r["ref"] == r["llm"] else "wrong"
        print(r["text"], "- reference:", r["ref"], "- LLM:", r["llm"], "-", res)

    print()
    print("Accuracy:", get_accuracy(REVIEWS) * 100, "%")

    print()
    print("Ambiguous cases:")
    for text, note in NOTES.items():
        print(text)
        print("  ", note)

    graph = build_graph(clean_orders(ORDERS), REVIEWS)

    print()
    print("similar to: neo4j style")
    print("Graph edges:")
    print()
    for a, rel, b in sorted(graph):
        print(show_edge(a, rel, b))

    print()
    print("Products bought by customers who left a negative review:")
    prods = find_products(graph)
    for p in prods:
        print(p)
    if not any(rel == "purchased" for a, rel, b in graph):
        print("No customer data")