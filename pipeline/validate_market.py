import os
import json
import time
import warnings
import contextlib
from pathlib import Path

import yfinance as yf

warnings.filterwarnings("ignore")

repo_root = Path(__file__).resolve().parent.parent

processed_file = repo_root / "data" / "processed_news.json"
ticker_file = repo_root / "data" / "company_tickers.json"
output_file = repo_root / "data" / "validated_output.json"

# ---------------- LOAD ----------------
with open(processed_file, "r", encoding="utf-8") as f:
    news_data = json.load(f)

with open(ticker_file, "r", encoding="utf-8") as f:
    ticker_map = json.load(f)


# ---------------- SAFE SENTIMENT ----------------
def parse_sentiment(value):
    try:
        return float(value)
    except:
        if isinstance(value, str):
            value = value.upper()
            if value == "POSITIVE":
                return 0.5
            elif value == "NEGATIVE":
                return -0.5
            elif value == "NEUTRAL":
                return 0.0
        return 0.0


# ---------------- FETCH STOCK ----------------
def get_stock_data(ticker):
    try:
        with open(os.devnull, "w") as f, \
             contextlib.redirect_stdout(f), \
             contextlib.redirect_stderr(f):

            df = yf.download(ticker, period="2d", progress=False)

        if df is None or df.empty:
            raise Exception("No data")

        price = float(df["Close"].iloc[-1])

        if len(df) > 1:
            prev = float(df["Close"].iloc[-2])
            change = ((price - prev) / prev) * 100
        else:
            change = 0.0

        return price, change, True

    except:
        return None, None, False


# ---------------- DECISION ----------------
def get_decision(sentiment):
    if sentiment > 0.05:
        return "BUY"
    elif sentiment < -0.05:
        return "SELL"
    else:
        return "HOLD"


# ---------------- VALIDATE ----------------
def validate(company, sentiment, ticker):

    price, change, real = get_stock_data(ticker)

    decision = get_decision(sentiment)

    if not real:
        return {
            "company": company,
            "ticker": ticker,
            "sentiment": sentiment,
            "decision": decision,
            "price": None,
            "change": None,
            "status": "NO_DATA"
        }

    if sentiment > 0 and change > 0:
        status = "BULLISH_MATCH"
    elif sentiment < 0 and change < 0:
        status = "BEARISH_MATCH"
    else:
        status = "MISMATCH"

    return {
        "company": company,
        "ticker": ticker,
        "sentiment": round(sentiment, 3),
        "decision": decision,
        "price": round(price, 2),
        "change": round(change, 2),
        "status": status
    }


# ---------------- MAIN ----------------
def main():

    print("\n🚀 RUNNING VALIDATION...\n")

    results = []
    seen = set()

    for item in news_data:

        company = item.get("company")
        sentiment = parse_sentiment(item.get("sentiment", 0))

        if not company or company in seen:
            continue

        seen.add(company)

        ticker = ticker_map.get(company)

        if not ticker:
            print(f"{company}: ❌ No ticker")
            continue

        result = validate(company, sentiment, ticker)
        results.append(result)

        print(f"{company} → {result['decision']} | {result['status']}")

        time.sleep(0.5)

    with open(output_file, "w") as f:
        json.dump(results, f, indent=4)

    print("\n✅ Saved → data/validated_output.json")


# ---------------- RUN ----------------
if __name__ == "__main__":
    main()