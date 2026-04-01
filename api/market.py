from fastapi import APIRouter, HTTPException, Query
import yfinance as yf
import pandas as pd
from typing import List, Dict, Any

router = APIRouter()

TICKERS = {
    "RELIANCE": "RELIANCE.NS",
    "HDFCBANK": "HDFCBANK.NS",
    "INFY": "INFY.NS",
    "TCS": "TCS.NS",
    "WIPRO": "WIPRO.NS",
    "ADANIENT": "ADANIENT.NS",
    "AAPL": "AAPL",
    "MSFT": "MSFT",
    "TSLA": "TSLA",
    "GOOGL": "GOOGL"
}

@router.get("/search", response_model=List[Dict[str, str]])
def search_stock(q: str = Query(..., min_length=1)):
    """Smart Search System: Autocomplete tickers"""
    q_lower = q.lower()
    results = []
    
    # Very basic static autocomplete. In production, we could query a full ticker database.
    for name, symbol in TICKERS.items():
        if q_lower in name.lower() or q_lower in symbol.lower():
            results.append({"name": name, "symbol": symbol})
            
    # Always include the exact match just in case
    if not any(res["symbol"].lower() == q_lower for res in results):
        results.append({"name": q.upper(), "symbol": q.upper()})
        
    return results

@router.get("/stock/{ticker}/data")
def get_stock_data(ticker: str, period: str = "1mo", interval: str = "1d"):
    """
    Fetch OHLCV Data + Calculate Technicals (EMA20, EMA50, RSI)
    """
    try:
        data = yf.download(ticker, period=period, interval=interval, progress=False)
        if data.empty:
            raise HTTPException(status_code=404, detail="Ticker data not found")
        
        # Calculate EMA
        data['EMA20'] = data['Close'].ewm(span=20, adjust=False).mean()
        data['EMA50'] = data['Close'].ewm(span=50, adjust=False).mean()
        
        # Calculate RSI
        delta = data['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        data['RSI'] = 100 - (100 / (1 + rs))
        
        # Fill NaN values to avoid JSON serialization errors
        data.fillna(0, inplace=True)
        
        # Format response
        records = []
        for index, row in data.iterrows():
            records.append({
                "time": index.isoformat() if hasattr(index, "isoformat") else str(index),
                "open": float(row["Open"]),
                "high": float(row["High"]),
                "low": float(row["Low"]),
                "close": float(row["Close"]),
                "volume": int(row["Volume"]),
                "ema20": float(row["EMA20"]),
                "ema50": float(row["EMA50"]),
                "rsi": float(row["RSI"])
            })
            
        return {"ticker": ticker, "data": records}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
