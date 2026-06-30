## CISI Search Engine

A simple Information Retrieval (IR) system built from scratch using the **CISI dataset**.  
This project implements the complete retrieval pipeline including preprocessing, inverted indexing, TF-IDF weighting,
and cosine similarity ranking.

---

### CISI Dataset

CISI is a classic information retrieval (IR) test collection used to develop and evaluate document search and ranking
systems. Although small by modern standards, it remains a widely used educational and benchmarking dataset because it
provides a complete corpus of documents, user queries, and known relevance judgments for evaluation.

### Purpose

The dataset was created from material collected by the Centre for Inventions and Scientific Information (CISI). Its goal
is to support research on information retrieval by allowing researchers to measure how effectively a search system
retrieves relevant documents for a given query.

### Dataset structure

The standard CISI collection contains:
1,460 documents,
112 queries,
A set of relevance judgments (often stored in CISI.REL) indicating which documents are relevant to each query.

---

### Features

This project implements:

- Document loading and parsing
- Text preprocessing
- Stopword removal
- Lemmatization
- Inverted index construction
- TF weighting
- IDF weighting
- TF-IDF vector space model
- Cosine similarity ranking
- Top-k retrieval
- Streamlit UI

### Retrieval Pipeline

The system follows these steps:

1. Preprocessing

Each document is processed through: lowercasing, tokenization, stopword removal, lemmatization, and cleaning punctuation
and special character

2. Inverted Index

Terms are mapped to document IDs

3. TF Weighting

TF is computed using logarithmic weighting: w(t,d) = 1 + log10(tf(t,d))

4. IDF Weighting

IDF is computed as: idf(t) = log10(N / df(t))

N = total number of documents, df(t) = number of documents containing term t

5. TF-IDF Vector Construction

Final term weights: tf-idf(t,d) = tf(t,d) × idf(t)

Each document is represented as a vector.

6. Query Processing

The query is preprocessed using the same pipeline and converted into a TF-IDF vector.

7. Ranking

Similarity between query and documents is calculated using cosine similarity: cos(θ) = (A · B) / (||A|| ||B||)

Documents are ranked based on similarity scores.

---

### Installation

Clone the repository:

```bash
git clone https://github.com/AvaGhiasian/CISI-Search-Engine
cd cisi-search-engine
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / macOS

```bash
source .venv/bin/activate
```

Install required dependencies:

```bash
pip install -r requirements.txt
```

---

### Running the Project

#### CLI Mode

```bash
python main.py
```

---

#### Streamlit UI

```bash
streamlit run ui/streamlit_app.py
```

---

### Example Query

```text
I am interested in studying computer engineering at university.
```
---
ّThis project was developed for the **Information Retrieval** course as part of my undergraduate studies.  
It marks the final course project of my four-year Bachelor's journey in Software Engineering. 