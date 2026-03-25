import json
from collections import defaultdict
from pathlib import Path

# Prefer annotated file if available
data_path = Path("data/news_annotated.json") if Path("data/news_annotated.json").exists() else Path("data/news.json")

with open(data_path, "r", encoding="utf-8") as f:
    news_data = json.load(f)

company_scores = defaultdict(list)

for item in news_data:

    company = item.get("company")
    sentiment = item.get("sentiment")

    if not company or not sentiment:
        continue

    if sentiment == "POSITIVE":
        score = 1
    elif sentiment == "NEGATIVE":
        score = -1
    else:
        score = 0

    company_scores[company].append(score)

print("\nCompany News Impact\n")

for company, scores in company_scores.items():

    impact = sum(scores) / len(scores)

    print(company)
    print("News Count:", len(scores))
    print("Impact Score:", round(impact,3))
    print()