import re
from nltk.tokenize import word_tokenize

def clean_words(text, stopwords_set):
    tokens = word_tokenize(text.lower())
    return [w for w in tokens if w.isalpha() and w not in stopwords_set]

def count_syllables(word):
    vowels = "aeiouy"
    count = len([c for c in word if c in vowels])
    if word.endswith(("es", "ed")):
        count -= 1
    return max(count, 1)

def count_personal_pronouns(text):
    pronouns = re.findall(r'\b(I|we|my|ours|us)\b', text, re.I)
    us_country = re.findall(r'\bUS\b', text)
    return len(pronouns) - len(us_country)