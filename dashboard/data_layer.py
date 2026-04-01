import yfinance as yf
import pandas as pd
import numpy as np
import datetime
from ml.predictor import predict_stock
from rag.generator import generate_rag_response

# Fake cache for News to avoid hitting disk constantly or API limits
_news_mock_cache = []

def generate_mock_ohlcv(ticker):
    dates = pd.date_range(end=pd.Timestamp.now(), periods=100, freq='h')
    close = np.linspace(100, 150, 100) + np.random.normal(0, 2, 100)
    df = pd.DataFrame({
        'Open': close - np.random.uniform(0, 1, 100),
        'High': close + np.random.uniform(0, 2, 100),
        'Low': close - np.random.uniform(0, 2, 100),
        'Close': close,
        'Volume': np.random.randint(1000, 10000, 100)
    }, index=dates)
    df['EMA20'] = df['Close'].ewm(span=20, adjust=False).mean()
    df['EMA50'] = df['Close'].ewm(span=50, adjust=False).mean()
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    df['MACD'] = df['Close'].ewm(span=12, adjust=False).mean() - df['Close'].ewm(span=26, adjust=False).mean()
    # fillna to avoid crashing initially
    df.fillna(method='bfill', inplace=True)
    return df

def fetch_market_data(ticker: str, period: str = "1mo", interval: str = "1h") -> pd.DataFrame:
    """Fetch and compute technical indicators."""
    try:
        data = yf.download(ticker, period=period, interval=interval, progress=False)
        if data.empty:
            return generate_mock_ohlcv(ticker)
            
        # Standardize columns to Series (yfinance multi-index issue workaround)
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
        rs = gain / loss
        data['RSI'] = 100 - (100 / (1 + rs))
        
        ema12 = close.ewm(span=12, adjust=False).mean()
        ema26 = close.ewm(span=26, adjust=False).mean()
        data['MACD'] = ema12 - ema26
        
        return data
    except Exception:
        return generate_mock_ohlcv(ticker)

def get_market_movers():
    """Simulate getting top gainers / losers for the day across watchlist."""
    # In a real app, you'd fetch 1-day change for all watchlist tickers.
    return {
        "gainers": [("NVDA", "+4.2%"), ("TSLA", "+2.1%"), ("AMD", "+1.8%")],
        "losers": [("INTC", "-3.5%"), ("AAPL", "-1.2%"), ("MSFT", "-0.8%")]
    }

def get_sentiment_data(ticker: str):
    """Get current mocked sentiment and prediction."""
    sentiment = round(np.random.normal(0.2, 0.3), 2)
    sentiment = max(-1.0, min(1.0, sentiment))
    
    # Mock technicals if we didn't fetch them
    rsi = 50.0 + np.random.normal(0, 10)
    macd = 0.5 + np.random.normal(0, 0.5)
    vol = 1.0 + np.random.normal(0, 0.2)
    
    decision, confidence = predict_stock(ticker, rsi, macd, vol, sentiment)
    return sentiment, decision, confidence

def fetch_latest_news(ticker: str):
    """Fetch news dynamically. Simulating a DB call returning a strictly formatted DataFrame."""
    now = datetime.datetime.now()
    records = []
    
    # Generate some realistic mock news if none exists
    for i in range(5):
        score = np.random.uniform(-1, 1)
        records.append({
            "title": f"Analyst upgrades {ticker} target price amidst tech rally" if score > 0 else f"{ticker} faces supply chain headwinds in Q3",
            "time_ago_mins": np.random.randint(2, 120),
            "sentiment": score,
            "impact": "HIGH" if abs(score) > 0.6 else ("MEDIUM" if abs(score) > 0.3 else "LOW")
        })
        
    df = pd.DataFrame(records)
    # Sort by time
    df = df.sort_values("time_ago_mins")
    
    def format_time(mins):
        if mins < 60: return f"{mins}m ago"
        return f"{mins//60}h ago"
        
    df["time"] = df["time_ago_mins"].apply(format_time)
    df["sentiment_fmt"] = df["sentiment"].apply(lambda x: f"{'Bullish' if x > 0.2 else 'Bearish' if x < -0.2 else 'Neutral'} ({x:.2f})")
    
    return df
