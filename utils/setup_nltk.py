import nltk


def setup_nltk():
    nltk.download("punkt")
    nltk.download("stopwords")
    nltk.download("wordnet")
    nltk.download('punkt_tab')


if __name__ == "__main__":
    setup_nltk()
