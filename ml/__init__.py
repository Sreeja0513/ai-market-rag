from pydantic import BaseModel

class MovementPrediction(BaseModel):
    ticker: str
    prediction: str
    confidence: float
