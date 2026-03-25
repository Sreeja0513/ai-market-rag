from transformers import pipeline

# Load model once
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

def analyze_sentiment(text):
    result = sentiment_pipeline(text[:512])[0]

    label = result["label"]
    score = result["score"]

    if label == "POSITIVE":
        return "POSITIVE", score
    else:
        return "NEGATIVE", -score