import math

from core.preprocessing import preprocess
from core.weighting import compute_tf


def build_query_vector(query, idf):
    tokens = preprocess(query)
    tf = compute_tf(tokens)
    vector = {}  # term -> tf-idf

    for term, value in tf.items():
        if term in idf:
            vector[term] = value * idf[term]

    return vector


def cosine_similarity(v1, v2):
    intersection = set(v1.keys()) & set(v2.keys())

    dot = 0
    for x in intersection:
        dot = dot + (v1[x] * v2[x])

    sum1 = 0
    for value in v1.values():
        sum1 = sum1 + (value ** 2)

    norm1 = math.sqrt(sum1)

    sum2 = 0
    for value in v2.values():
        sum2 = sum2 + (value ** 2)

    norm2 = math.sqrt(sum2)

    if norm1 == 0 or norm2 == 0:
        return 0

    return dot / (norm1 * norm2)


def search(query, document_vectors, idf):
    query_vector = build_query_vector(query, idf)
    scores = []

    for doc_id, vector in document_vectors.items():
        score = cosine_similarity(query_vector, vector)
        scores.append((doc_id, score))

    scores.sort(key=lambda x: x[1], reverse=True)

    return scores[:10]
