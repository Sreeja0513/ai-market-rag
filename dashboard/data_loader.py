import yfinance as yf
import pandas as pd
import numpy as np
import datetime
import streamlit as st
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from ml.predictor import predict_stock

import hashlib

def generate_mock_ohlcv(ticker):
    # Seed the random generator based on ticker so each company has a unique but stable chart
    np.random.seed(int(hashlib.md5(ticker.encode('utf-8')).hexdigest(), 16) % (2**32))
    dates = pd.date_range(end=pd.Timestamp.now(), periods=100, freq='15min')
    
    # Generate realistic random walk for price
    steps = np.random.normal(0, 1.5, 100)
    close_prices = 100 + steps.cumsum()
    open_prices = close_prices - np.random.normal(0, 1.0, 100)
    high_prices = np.maximum(close_prices, open_prices) + np.abs(np.random.normal(0, 0.5, 100))
    low_prices = np.minimum(close_prices, open_prices) - np.abs(np.random.normal(0, 0.5, 100))
    
    df = pd.DataFrame({
        'Open': open_prices,
        'High': high_prices,
        'Low': low_prices,
        'Close': close_prices,
        'Volume': np.random.randint(1000, 20000, 100)
    }, index=dates)
    
    df['EMA20'] = df['Close'].ewm(span=20, adjust=False).mean()
    df['EMA50'] = df['Close'].ewm(span=50, adjust=False).mean()
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    df['RSI'] = 100 - (100 / (1 + (gain / loss.replace(0, 1))))
    df['MACD'] = df['Close'].ewm(span=12, adjust=False).mean() - df['Close'].ewm(span=26, adjust=False).mean()
    # fillna to avoid crashing initially
    df.fillna(method='bfill', inplace=True)
    return df

# Removed cache decorator to guarantee fresh fetch (5d, 15m)
def fetch_market_data(ticker: str, period: str = "5d", interval: str = "15m") -> pd.DataFrame:
    try:
        data = yf.download(ticker, period=period, interval=interval, progress=False)
        if data.empty:
            return generate_mock_ohlcv(ticker)
        
        if isinstance(data.columns, pd.MultiIndex):
            close = data['Close'].squeeze()
            data = data.copy()
            data.columns = [col[0] for col in data.columns]
        else:
            close = data['Close']
            
        data['EMA20'] = close.ewm(span=20, adjust=False).mean()
        data['EMA50'] = close.ewm(span=50, adjust=False).mean()
        
        delta = close.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss.replace(0, 1) # prevent div by zero
        data['RSI'] = 100 - (100 / (1 + rs))
        
        ema12 = close.ewm(span=12, adjust=False).mean()
        ema26 = close.ewm(span=26, adjust=False).mean()
        data['MACD'] = ema12 - ema26
        
        data.fillna(method='bfill', inplace=True)
        return data
    except Exception:
        return generate_mock_ohlcv(ticker)

@st.cache_data(ttl=60, show_spinner=False)
def get_watchlist_data(tickers):
    results = []
    for t in tickers:
        sentiment = np.random.uniform(-1, 1)
        # Using exact requirements
        results.append({
            "ticker": t,
            "name": t.split(".")[0],
            "Market Bias": sentiment,
            "News Volume": np.random.randint(2, 20),
        })
    return results

def get_signal_data(ticker: str):
    sentiment = round(np.random.normal(0.2, 0.4), 2)
    sentiment = max(-1.0, min(1.0, sentiment))
    
    rsi = 50.0 + np.random.normal(0, 10)
    macd = 0.5 + np.random.normal(0, 0.5)
    vol = 1.0 + np.random.normal(0, 0.2)
    
    decision, confidence = predict_stock(ticker, rsi, macd, vol, sentiment)
    # Ensure signal rules match exactly: IF > 0.05 BUY, < -0.05 SELL, else HOLD
    if sentiment > 0.05: decision = "BUY"
    elif sentiment < -0.05: decision = "SELL"
    else: decision = "HOLD"
    
    return sentiment, decision, confidence

@st.cache_data(ttl=60, show_spinner=False)
def fetch_latest_news(ticker: str):
    records = []
    for i in range(5):
        score = np.random.uniform(-1, 1)
        records.append({
            "Headline": f"Analyst upgrades {ticker} target price amidst tech rally" if score > 0 else f"{ticker} faces supply chain headwinds in Q3",
            "time_mins": np.random.randint(2, 120),
            "Bias": "Bullish" if score > 0.2 else "Bearish" if score < -0.2 else "Neutral",
            "Company": ticker
        })
        
    df = pd.DataFrame(records).sort_values("time_mins")
    df["Time"] = df["time_mins"].apply(lambda mins: f"{mins}m ago" if mins < 60 else f"{mins//60}h ago")
    return df

@st.cache_data(ttl=60, show_spinner=False)
def get_ipo_tracker():
    return pd.DataFrame([
        {"Company": "Stripe Inc.", "IPO Price": "$35.00", "Current Price": "$42.50", "Gain %": "+21.4%", "Status": "Active"},
        {"Company": "Databricks", "IPO Price": "TBD", "Current Price": "N/A", "Gain %": "N/A", "Status": "Upcoming"},
        {"Company": "Reddit", "IPO Price": "$34.00", "Current Price": "$50.15", "Gain %": "+47.5%", "Status": "Active"}
    ])

@st.cache_data(ttl=60, show_spinner=False)
def get_market_alerts():
    return [
        {"time": "2m ago", "text": "Unusual volume detected on MSFT Options."},
        {"time": "15m ago", "text": "Market Bias spike for NVDA: Sentiments turn overwhelmingly Bullish."},
        {"time": "1h ago", "text": "Federal Reserve indicates potential basis point holding."}
    ]

@st.cache_data(ttl=60, show_spinner=False)
def get_top_movers():
    return pd.DataFrame([
        {"Ticker": "AAPL", "Move": "+4.2%", "Status": "Gainer"},
        {"Ticker": "META", "Move": "+3.1%", "Status": "Gainer"},
        {"Ticker": "TSLA", "Move": "+2.8%", "Status": "Gainer"},
        {"Ticker": "NFLX", "Move": "-5.5%", "Status": "Loser"},
        {"Ticker": "AMZN", "Move": "-2.1%", "Status": "Loser"}
    ])

def get_autocomplete_list():
    return {
        "INFY.NS": "Infosys (INFY.NS)",
        "NAUKRI.NS": "Info Edge (NAUKRI.NS)",
        "RELIANCE.NS": "Reliance Ind (RELIANCE.NS)",
        "HDFCBANK.NS": "HDFC Bank (HDFCBANK.NS)",
        "TCS.NS": "TCS (TCS.NS)",
        "AAPL": "Apple Inc. (AAPL)",
        "MSFT": "Microsoft Corp. (MSFT)",
        "TSLA": "Tesla Inc. (TSLA)"
    }
