from utils.setup_nltk import setup_nltk

setup_nltk()

from core.indexer import build_inverted_index
from core.loader import load_documents
from core.weighting import compute_idf, compute_tfidf
from core.search import search

documents = load_documents("data/CISI.ALL")
inverted_index = build_inverted_index(documents)
document_vectors = compute_tfidf(documents)
idf = compute_idf(documents)

query = "I am interested in studying computer engineering at university."

results = search(query, document_vectors, idf)

for doc_id, score in results:
    print(doc_id, score)
