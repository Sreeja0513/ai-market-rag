import requests
import json
import xml.etree.ElementTree as ET
from pathlib import Path
import urllib3
import time
from concurrent.futures import ThreadPoolExecutor

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

COMPANIES = [
    "Reliance", "TCS", "Infosys", "HDFC Bank",
    "ICICI Bank", "Adani", "Wipro", "Nifty", "Sensex"
]

FETCH_INTERVAL = 60  # seconds


def fetch_single(company):
    news_list = []

    query = f"{company} stock"
    url = f"https://news.google.com/rss/search?q={query.replace(' ', '%20')}"

    try:
        response = requests.get(url, timeout=10, verify=False)
        root = ET.fromstring(response.content)
        items = root.findall(".//item")

        for item in items[:10]:
            title = item.find("title").text if item.find("title") is not None else ""
            link = item.find("link").text if item.find("link") is not None else ""
            pub_date = item.find("pubDate").text if item.find("pubDate") is not None else ""

            news_list.append({
                "title": title,
                "company": company,
                "time": pub_date,
                "link": link
            })

    except Exception as e:
        print(f"Error fetching {company}: {e}")

    return news_list


def fetch_news():
    all_news = []

    with ThreadPoolExecutor(max_workers=5) as executor:
        results = executor.map(fetch_single, COMPANIES)

    for res in results:
        all_news.extend(res)

    print("Fetched:", len(all_news), "articles")
    return all_news


def save_news(new_data):
    repo_root = Path(__file__).resolve().parent.parent
    file_path = repo_root / "data" / "live_news.json"

    if file_path.exists():
        with open(file_path, "r", encoding="utf-8") as f:
            old_data = json.load(f)
    else:
        old_data = []

    existing = {item["title"] for item in old_data}

    for news in new_data:
        if news["title"] not in existing:
            old_data.append(news)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(old_data, f, indent=4, ensure_ascii=False)

    print("Saved:", len(old_data), "total news")


def main():
    print("🚀 LIVE NEWS PIPELINE STARTED\n")

    while True:
        news = fetch_news()
        if news:
            save_news(news)

        print("Sleeping...\n")
        time.sleep(FETCH_INTERVAL)


if __name__ == "__main__":
    main()