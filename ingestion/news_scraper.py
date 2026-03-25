import requests
import json
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
import urllib3

# 🔥 disable SSL verification warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def fetch_news(limit=50):

    url = "https://news.google.com/rss/search?q=stock%20market"

    print("🚀 Fetching news...")

    try:
        response = requests.get(
            url,
            timeout=15,
            verify=False   # ✅ SSL FIX
        )
    except Exception as e:
        print("❌ Error fetching news:", e)
        return []

    root = ET.fromstring(response.content)
    items = root.findall(".//item")

    news_list = []

    for item in items[:limit]:
        title = item.find("title").text
        link = item.find("link").text
        pub_date = item.find("pubDate").text

        news_list.append({
            "title": title,
            "content": title,
            "link": link,
            "published": pub_date,
            "collected_at": datetime.utcnow().isoformat()
        })

    print(f"✅ Collected {len(news_list)} articles")

    return news_list


def save_news(news):
    base = Path(__file__).resolve().parent.parent
    path = base / "data" / "news.json"

    with open(path, "w", encoding="utf-8") as f:
        json.dump(news, f, indent=4)

    print("💾 News saved")


if __name__ == "__main__":
    news = fetch_news()

    if news:
        save_news(news)
    else:
        print("❌ No news collected")