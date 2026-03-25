# Save as c:\ai-market-rag\analysis\annotate_news.py
import json
import re
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
data_path = repo_root / "data" / "news.json"
out_path = repo_root / "data" / "news_annotated.json"

try:
    print(f"Reading input: {data_path}", flush=True)
    with data_path.open("r", encoding="utf-8") as f:
        items = json.load(f)
    print(f"Loaded {len(items)} items", flush=True)
except Exception as e:
    import traceback
    print("Failed to read news.json:", e, flush=True)
    traceback.print_exc()
    raise

# very small lexicon used as fallback
POS = {"up","gain","gains","rise","rising","profit","record","strong"}
NEG = {"down","fall","falls","loss","losses","drop","drops","crash","decline","weak"}

def lex_sentiment(text):
    tokens = re.findall(r"\w+", (text or "").lower())
    pos = sum(1 for t in tokens if t in POS)
    neg = sum(1 for t in tokens if t in NEG)
    score = pos - neg
    compound = score / max(len(tokens),1)
    if compound >= 0.05:
        label = "POSITIVE"
    elif compound <= -0.05:
        label = "NEGATIVE"
    else:
        label = "NEUTRAL"
    return label

def simple_company(title):
    # heuristic: take capitalized words (longer than 1 char) as candidate companies,
    # prefer multi-token sequences (e.g., "Tata Motors")
    words = re.findall(r"[A-Z][a-zA-Z0-9&\-']{1,}", title or "")
    if not words:
        return None
    # join sequence of adjacent capitalized words that appear near each other
    # simple approach: return first 1-3 tokens joined
    return " ".join(words[:3])

try:
    annotated = []
    for x in items:
        title = x.get("title", "")
        company = x.get("company") or simple_company(title)
        sentiment = x.get("sentiment") or lex_sentiment(title)
        y = dict(x)  # copy
        if company:
            y["company"] = company
        y["sentiment"] = sentiment
        annotated.append(y)

    print(f"Writing annotated output: {out_path}", flush=True)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(annotated, f, indent=2, ensure_ascii=False)

    print("Wrote annotated file:", out_path, flush=True)
    print("Annotated items:", sum(1 for x in annotated if 'company' in x and 'sentiment' in x), flush=True)
except Exception as e:
    import traceback
    print("Failed during annotation:", e, flush=True)
    traceback.print_exc()
    raise