"""FAQ matching: NLTK preprocessing, TF-IDF vectors and cosine similarity."""
import json
from pathlib import Path

from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

STOP_WORDS = set("a an the is are am be do does i my me we you your to of in on for "
                 "and or it this that what how where can should there about tell".split())
FALLBACK = "Sorry, I don't know that yet. Try asking about tasks, submission, perks or contact."
stemmer = PorterStemmer()


def preprocess(text):
    """Lowercase, tokenize, drop punctuation and stop words, then stem."""
    words = wordpunct_tokenize(text.lower())
    return [stemmer.stem(w) for w in words if w.isalnum() and w not in STOP_WORDS]


class FAQBot:
    def __init__(self, path=Path(__file__).with_name("faqs.json")):
        faqs = json.loads(Path(path).read_text(encoding="utf-8"))
        # Every phrasing of a question points to the same answer.
        pairs = [(q, faq["answer"]) for faq in faqs for q in faq["questions"]]
        self.questions = [q for q, _ in pairs]
        self.answers = [a for _, a in pairs]
        self.vectorizer = TfidfVectorizer(analyzer=preprocess)
        self.matrix = self.vectorizer.fit_transform(self.questions)

    def reply(self, message, threshold=0.25):
        """Return (answer, similarity score) for the closest FAQ."""
        scores = cosine_similarity(self.vectorizer.transform([message]), self.matrix)[0]
        best = scores.argmax()
        if scores[best] < threshold:
            return FALLBACK, float(scores[best])
        return self.answers[best], float(scores[best])
