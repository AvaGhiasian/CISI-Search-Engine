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

The accompanying files typically include:

CISI.ALL – the document collection, including document IDs, titles, authors, and text.

CISI.QRY – the query set.

CISI.REL – the query-to-document relevance mappings used as the ground truth for evaluation.