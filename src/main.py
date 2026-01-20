import os
import pandas as pd
import numpy as np
import nltk

from utils import clean_words, count_syllables, count_personal_pronouns
from sentiment import calculate_sentiment
from readability import calculate_readability

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)


def load_words(filepath):
    with open(filepath, encoding="ISO-8859-1") as f:
        return set(
            word.strip().lower()
            for word in f
            if word.strip() and not word.startswith(";")
        )


def run_pipeline():

    #Function to run the text analysis.

    print("Starting Text Analysis")

    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

    DATA_DIR = os.path.join(BASE_DIR, "data")
    DICT_DIR = os.path.join(BASE_DIR, "dictionaries")

    ARTICLES_DIR = os.path.join(DATA_DIR, "raw", "articles_text")
    INPUT_FILE = os.path.join(DATA_DIR, "input", "input.xlsx")
    OUTPUT_FILE = os.path.join(DATA_DIR, "output", "output_data_structure.xlsx")

    # Load dictionaries
    positive_words = load_words(os.path.join(DICT_DIR, "positive-words.txt"))
    negative_words = load_words(os.path.join(DICT_DIR, "negative-words.txt"))

    # Load stopwords
    stopwords_dir = os.path.join(DICT_DIR, "stopwords")
    stopwords_set = set()

    for file in os.listdir(stopwords_dir):
        stopwords_set.update(load_words(os.path.join(stopwords_dir, file)))

    print("Dictionaries and stopwords loaded")

    # Load input Excel
    input_df = pd.read_excel(INPUT_FILE)

    results = []

    for _, row in input_df.iterrows():
        url_id = row["URL_ID"]
        url = row["URL"]

        file_path = os.path.join(ARTICLES_DIR, f"{url_id}.txt")

        if not os.path.exists(file_path):
            print(f"File not found for URL_ID {url_id}, skipping...")
            continue

        with open(file_path, encoding="utf-8") as f:
            text = f.read()

        words = clean_words(text, stopwords_set)

        if not words:
            continue

        # Sentiment
        pos, neg, polarity, subjectivity = calculate_sentiment(
            words, positive_words, negative_words
        )

        # Readability
        avg_len, complex_cnt, pct_complex, fog = calculate_readability(text, words)

        # Linguistic metrics
        syllable_per_word = np.mean([count_syllables(w) for w in words])
        pronouns = count_personal_pronouns(text)
        avg_word_len = np.mean([len(w) for w in words])

        results.append([
            url_id, url, pos, neg, polarity, subjectivity,
            avg_len, pct_complex, fog, avg_len,
            complex_cnt, len(words), syllable_per_word, pronouns, avg_word_len
        ])

    columns = [
        "URL_ID", "URL", "POSITIVE SCORE", "NEGATIVE SCORE", "POLARITY SCORE",
        "SUBJECTIVITY SCORE", "AVG SENTENCE LENGTH", "PERCENTAGE OF COMPLEX WORDS",
        "FOG INDEX", "AVG NUMBER OF WORDS PER SENTENCE", "COMPLEX WORD COUNT",
        "WORD COUNT", "SYLLABLE PER WORD", "PERSONAL PRONOUNS", "AVG WORD LENGTH"
    ]

    output_df = pd.DataFrame(results, columns=columns)
    output_df.to_excel(OUTPUT_FILE, index=False)

    print("completed successfully!")
    print(f"Output saved at: {OUTPUT_FILE}")
