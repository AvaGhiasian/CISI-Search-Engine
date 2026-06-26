from collections import defaultdict

from core.preprocessing import preprocess


def build_inverted_index(documents):
    index = defaultdict(list)
    for doc_id, text in documents.items():
        tokens = preprocess(text)
        for term in set(tokens):
            index[term].append(doc_id)

    for term in index:
        index[term].sort()

    return dict(sorted(index.items()))
