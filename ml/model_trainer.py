import numpy as np
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

model_path = "ml/rf_model.pkl"

def train_dummy_model():
    """
    Train a minimal RandomForest on synthetic data representing 
    (RSI, EMA20-EMA50 cross, Volume diff %, Avg Sentiment).
    Real world: load actual history dataframe here.
    """
    # Features: [RSI, MACD_like, Vol_momentum, Sentiment_score]
    X = np.random.rand(1000, 4)
    # Scaling to match reality roughly (RSI 0-100, Sentiment -1 to 1)
    X[:, 0] = X[:, 0] * 100 
    X[:, 1] = (X[:, 1] - 0.5) * 5
    X[:, 2] = X[:, 2] * 2
    X[:, 3] = (X[:, 3] - 0.5) * 2

    # y=1 (UP) if RSI < 70 and Sentiment > 0 and MACD > 0
    y = ((X[:, 0] < 70) & (X[:, 3] > 0) & (X[:, 1] > -1)).astype(int)
    
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X, y)
    
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    with open(model_path, "wb") as f:
        pickle.dump(clf, f)
        
def get_model():
    if not os.path.exists(model_path):
        train_dummy_model()
    with open(model_path, "rb") as f:
        return pickle.load(f)
