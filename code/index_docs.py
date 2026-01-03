from sklearn.feature_extraction.text import TfidfVectorizer

class Retriever:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.vectors = None
        self.documents = None

    def build_index(self, documents):
        self.documents = documents
        self.vectors = self.vectorizer.fit_transform(documents)

    def retrieve(self, query, top_k=3):
        query_vec = self.vectorizer.transform([query])
        scores = (self.vectors @ query_vec.T).toarray().ravel()
        top_indices = scores.argsort()[-top_k:][::-1]

        return [self.documents[i] for i in top_indices]
