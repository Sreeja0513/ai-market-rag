import json
from pathlib import Path
from analysis.sentiment_analyzer import analyze_sentiment

COMPANIES = [
    "Reliance", "TCS", "Infosys", "HDFC Bank",
    "ICICI Bank", "Wipro", "Adani", "Nifty", "Sensex"
]

def extract_company(text):
    for c in COMPANIES:
        if c.lower() in text.lower():
            return c
    return "Other"


def process_news():
    base = Path(__file__).resolve().parent.parent
    input_path = base / "data" / "news.json"
    output_path = base / "data" / "processed_news.json"

    with open(input_path, "r", encoding="utf-8") as f:
        news = json.load(f)

    processed = []

    for item in news:
        sentiment, score = analyze_sentiment(item["content"])
        company = extract_company(item["content"])

        processed.append({
            "company": company,
            "title": item["title"],
            "sentiment": sentiment,
            "score": score,
            "time": item["published"],
            "collected_at": item["collected_at"]
        })

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(processed, f, indent=4)

    print("✅ Processed news saved")


if __name__ == "__main__":
    process_news()