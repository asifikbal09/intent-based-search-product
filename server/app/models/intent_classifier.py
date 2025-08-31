import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

class IntentClassifier:
    def __init__(self, model_path: str, vectorizer_path: str):
        self.model_path = model_path
        self.vectorizer_path = vectorizer_path
        self.model = None
        self.vectorizer = None
        self._load()

    def _load(self):
        if os.path.exists(self.model_path) and os.path.exists(self.vectorizer_path):
            with open(self.model_path, "rb") as f:
                self.model = pickle.load(f)
            with open(self.vectorizer_path, "rb") as f:
                self.vectorizer = pickle.load(f)

    def is_ready(self) -> bool:
        return self.model is not None and self.vectorizer is not None

    def predict_intent(self, text: str) -> str:
        if not self.is_ready():
            return "unknown"
        X = self.vectorizer.transform([text])
        return self.model.predict(X)[0]


# ---------------------------
# Module-level singleton for easy import
# ---------------------------
_model_path = "storage/intent_model.pkl"
_vectorizer_path = "storage/intent_vectorizer.pkl"

classifier = IntentClassifier(_model_path, _vectorizer_path)

def predict_intent(text: str) -> str:
    return classifier.predict_intent(text)
