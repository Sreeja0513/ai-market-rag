from ml.model_trainer import get_model
import numpy as np
import random

def predict_stock(ticker: str, rsi: float, macd: float, vol: float, sentiment: float) -> tuple:
    clf = get_model()
    
    # Normally we'd fetch actual current RSI and Sentiment here, but we pass them via API or calc
    features = np.array([[rsi, macd, vol, sentiment]])
    
    pred = clf.predict(features)[0]
    proba = clf.predict_proba(features)[0]
    
    decision = "UP" if pred == 1 else "DOWN"
    confidence = max(proba) * 100.0
    
    return decision, confidence
