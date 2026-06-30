from core.loader import load_documents
from core.indexer import build_inverted_index
from core.weighting import compute_tfidf, compute_idf
from core.search import search


class SearchEngine:
    def __init__(self):
        self.documents = load_documents("data/CISI.ALL")
        self.inverted_index = build_inverted_index(self.documents)
        self.document_vectors = compute_tfidf(self.documents)
        self.idf = compute_idf(self.documents)

    def search(self, query):
        return search(query, self.document_vectors, self.idf)