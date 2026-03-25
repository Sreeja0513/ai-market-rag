import json
from pathlib import Path

def main():

    repo_root = Path(__file__).resolve().parent.parent
    data_file = repo_root / "data" / "processed_news.json"

    with open(data_file, "r", encoding="utf-8") as f:
        news_data = json.load(f)

    company_scores = {}

    for item in news_data:

        company = item.get("company")
        score = item.get("score", 0)

        if not company:
            continue

        if company not in company_scores:
            company_scores[company] = []

        company_scores[company].append(score)

    results = []

    for company, scores in company_scores.items():

        avg_score = sum(scores) / len(scores)

        results.append({
            "company": company,
            "score": avg_score
        })

    # sort
    results.sort(key=lambda x: x["score"], reverse=True)

    print("\n🔥 TOP 5 BULLISH STOCKS\n")

    for r in results[:5]:
        print(r["company"], "|", round(r["score"], 3))

    print("\n🔻 TOP 5 BEARISH STOCKS\n")

    for r in results[-5:]:
        print(r["company"], "|", round(r["score"], 3))


if __name__ == "__main__":
    main()