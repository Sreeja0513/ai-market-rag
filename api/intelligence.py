from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Dict, Any, List
import random

from ml.predictor import predict_stock
from rag.generator import generate_rag_response

router = APIRouter()

class ChatRequest(BaseModel):
    query: str
    ticker: str = None # context stock

@router.get("/sentiment")
def get_sentiment(ticker: str):
    """
    Fetch current AI sentiment score for the ticker.
    In production, this queries the Processed News DB.
    """
    # Mocking standard distribution centered on slightly positive
    score = round(random.gauss(0.1, 0.4), 2)
    score = max(-1.0, min(1.0, score)) # clamp between -1 and 1
    
    decision = "BUY" if score > 0.05 else "SELL" if score < -0.05 else "HOLD"
    
    return {
        "ticker": ticker,
        "score": score,
        "decision": decision,
        "news_count": random.randint(5, 50)
    }

@router.get("/predict")
def predict_movement(ticker: str):
    """
    Run the ML model to predict price movement (UP/DOWN) + Confidence %
    """
    # Generate some current features dynamically or fetch from yfinance cache.
    # Currently mocked feature values.
    rsi = random.uniform(30.0, 75.0)
    macd = random.uniform(-2.0, 3.0)
    vol = random.uniform(0.5, 2.5)
    sentiment = random.uniform(-1.0, 1.0)
    
    decision, confidence = predict_stock(ticker, rsi, macd, vol, sentiment)
    
    return {
        "ticker": ticker,
        "prediction": decision,
        "confidence": round(confidence, 2)
    }

@router.post("/rag-query")
def chat_with_rag(req: ChatRequest):
    """
    Query the vector DB (FAISS) based on user prompt, pass to OpenAI LLM.
    """
    answer, sources = generate_rag_response(req.query, req.ticker)
    
    return {
        "query": req.query,
        "answer": answer,
        "sources": sources
    }
