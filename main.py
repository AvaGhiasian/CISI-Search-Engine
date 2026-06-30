from utils.setup_nltk import setup_nltk
from core.engine import SearchEngine

setup_nltk()

engine = SearchEngine()

query = "I am interested in studying computer engineering at university."

results = engine.search(query)

print("*********** Top Ten Documents ***********")
for doc_id, score in results:
    print("Document ", doc_id, "- Score: ", score)
