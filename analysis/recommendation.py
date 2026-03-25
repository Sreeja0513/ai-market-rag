import json
from pathlib import Path
from collections import defaultdict

def generate_recommendations():
    base = Path(__file__).resolve().parent.parent
    path = base / "data" / "processed_news.json"

    with open(path, "r") as f:
        data = json.load(f)

    scores = defaultdict(list)

    for item in data:
        scores[item["company"]].append(item["score"])

    results = []

    for company, vals in scores.items():
        avg = sum(vals) / len(vals)

        if avg > 0.05:
            decision = "BUY"
        elif avg < -0.05:
            decision = "SELL"
        else:
            decision = "HOLD"

        results.append((company, avg, decision))

    return results


if __name__ == "__main__":
    res = generate_recommendations()
    for c, s, d in res:
        print(f"{c} → {d} ({round(s,3)})")