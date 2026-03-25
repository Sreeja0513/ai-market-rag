import json
from pathlib import Path

def main():

    repo_root = Path(__file__).resolve().parent.parent
    data_file = repo_root / "data" / "processed_news.json"

    print("Reading file:", data_file)

    with open(data_file, "r", encoding="utf-8") as f:
        news_data = json.load(f)

    print("Total news loaded:", len(news_data))  # DEBUG

    company_scores = {}

    for item in news_data:

        print("Processing:", item["title"])  # DEBUG

        company = item.get("company")
        score = item.get("score", 0)

        if not company:
            continue

        if company not in company_scores:
            company_scores[company] = []

        company_scores[company].append(score)

    print("\n============================")
    print("Market News Impact")
    print("============================\n")

    if not company_scores:
        print("❌ No companies found")
        return

    for company, scores in company_scores.items():

        avg_score = sum(scores) / len(scores)

        if avg_score > 0.05:
            signal = "BULLISH"
        elif avg_score < -0.05:
            signal = "BEARISH"
        else:
            signal = "NEUTRAL"

        print(f"Company: {company}")
        print(f"News Count: {len(scores)}")
        print(f"Average Sentiment: {round(avg_score,3)}")
        print(f"Signal: {signal}")
        print("-" * 40)


if __name__ == "__main__":
    print("🚀 Script started\n")
    main()