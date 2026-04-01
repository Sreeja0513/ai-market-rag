import json
import os
import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer
import logging

logger = logging.getLogger(__name__)

class VectorStore:
    def __init__(self, data_path="data/processed_news.json", index_path="data/faiss_index.bin", meta_path="data/faiss_meta.pkl"):
        self.data_path = data_path
        self.index_path = index_path
        self.meta_path = meta_path
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.documents = []
        self.load_or_build_index()

    def build_index(self):
        logger.info(f"Building FAISS index from {self.data_path}...")
        if not os.path.exists(self.data_path):
            logger.warning(f"Data file {self.data_path} not found. Vector DB is empty.")
            return

        with open(self.data_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if not data:
            return

        texts = []
        self.documents = []
        for item in data:
            title = item.get("title", "")
            company = item.get("company", "")
            score = item.get("score", 0.0)
            text = f"{company}: {title} (Sentiment Score: {score})"
            texts.append(text)
            self.documents.append(item)

        if not texts:
            return

        embeddings = self.model.encode(texts, show_progress_bar=False)
        embeddings = np.array(embeddings).astype("float32")

        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)

        faiss.write_index(self.index, self.index_path)
        with open(self.meta_path, "wb") as f:
            pickle.dump(self.documents, f)
        
        logger.info(f"Built and saved FAISS index with {len(texts)} documents.")

    def load_or_build_index(self):
        if os.path.exists(self.index_path) and os.path.exists(self.meta_path):
            logger.info("Loading existing FAISS index.")
            self.index = faiss.read_index(self.index_path)
            with open(self.meta_path, "rb") as f:
                self.documents = pickle.load(f)
        else:
            self.build_index()

    def search(self, query: str, top_k: int = 3):
        if self.index is None or not self.documents:
            return []

        query_embedding = self.model.encode([query])
        query_embedding = np.array(query_embedding).astype("float32")
        
        D, I = self.index.search(query_embedding, top_k)
        
        results = []
        for idx in I[0]:
            if idx != -1 and idx < len(self.documents):
                results.append(self.documents[idx])
                
        return results

# Singleton instance
store = VectorStore()
