import json
from pathlib import Path
import sys


def load_nlp():
    print("Loading NLP model...", flush=True)
    try:
        # Import spacy locally so that module import errors don't crash the script
        import spacy
        try:
            nlp = spacy.load("en_core_web_sm")
            return nlp
        except Exception as e:
            print("Could not load 'en_core_web_sm':", str(e), flush=True)
            print("If you want full NER support, install the model with:\n    python -m spacy download en_core_web_sm", flush=True)
            print("Attempting to fall back to a blank 'en' model (NER may be unavailable).", flush=True)
            try:
                return spacy.blank("en")
            except Exception as e2:
                print("Failed to create a blank 'en' model:", str(e2), file=sys.stderr, flush=True)
                # fall through to dummy fallback
    except Exception as import_err:
        print(f"spaCy import failed: {import_err}", flush=True)

    # Dummy fallback NLP: no NER, safe to call
    class DummyDoc:
        def __init__(self, text):
            self.text = text
            self.ents = []

    class DummyNLP:
        pipe_names = []

        def __call__(self, text):
            return DummyDoc(text)

    print("Using fallback DummyNLP (no NER).", flush=True)
    return DummyNLP()


def load_news_data():
    # Determine path relative to repository root (parent of the nlp folder)
    data_path = Path(__file__).resolve().parent.parent / "data" / "news.json"
    if not data_path.exists():
        # try a fallback relative path (current working directory)
        alt = Path("data") / "news.json"
        if alt.exists():
            data_path = alt
        else:
            raise FileNotFoundError(f"news.json not found at {data_path} or {alt}")

    print(f"Loading news data from: {data_path}", flush=True)
    with data_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("news.json should contain a JSON array of news items")

    print("News loaded:", len(data), flush=True)
    return data


def extract_companies(nlp, text):
    if not text:
        return []
    doc = nlp(text)
    companies = []
    # only try NER if present
    if "ner" in nlp.pipe_names:
        for ent in doc.ents:
            if ent.label_ == "ORG":
                companies.append(ent.text)
    else:
        # No NER available in the model
        pass
    return companies


def main():
    nlp = load_nlp()
    news_data = load_news_data()

    for item in news_data:
        # favor title, fall back to content
        text = item.get("title") or item.get("content") or ""
        companies = extract_companies(nlp, text)
        print("\nNews:", text, flush=True)
        if companies:
            # deduplicate while preserving order
            seen = set()
            unique = []
            for c in companies:
                if c not in seen:
                    seen.add(c)
                    unique.append(c)
            print("Companies detected:", unique, flush=True)
        else:
            print("Companies detected: []", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error running company extractor:", str(e), file=sys.stderr)
        raise