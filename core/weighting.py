import math
from collections import Counter

from core.preprocessing import preprocess


def compute_tf(tokens):
    counts = Counter(tokens)
    tf = {}

    for term, freq in counts.items():
        if freq > 0:
            tf[term] = 1 + math.log10(freq)
        else:
            tf[term] = 0

    return tf


def compute_idf(documents):
    total_docs = len(documents)  # N in ifd formula
    df = {}  # number of docs containing specific term
    idf = {}

    for text in documents.values():
        terms = set(preprocess(text))
        for term in terms:
            df[term] = df.get(term, 0) + 1

    for term, freq in df.items():
        idf[term] = math.log(total_docs / freq)

    return idf


def compute_tfidf(documents):
    """ tf-idf(t,d) = tf(t,d) * idf(t,d) """
    idf = compute_idf(documents)
    vectors = {}

    for doc_id, text in documents.items():
        tokens = preprocess(text)
        tf = compute_tf(tokens)
        vector = {}
        for term, tf_value in tf.items():
            vector[term] = tf_value * idf[term]

        vectors[doc_id] = vector

    return vectors
