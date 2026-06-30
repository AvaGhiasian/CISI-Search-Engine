import sys
import os
import streamlit as st

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.setup_nltk import setup_nltk
from core.engine import SearchEngine

setup_nltk()

engine = SearchEngine()

st.title("CISI Search Engine")

query = st.text_input("Enter your query")

if query:
    results = engine.search(query)

    for doc_id, score in results:
        st.write(doc_id, score)
