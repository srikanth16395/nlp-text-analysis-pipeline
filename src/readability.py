from nltk.tokenize import sent_tokenize
from utils import count_syllables

def is_complex(word):
    return count_syllables(word) > 2

def calculate_readability(text, words):
    sentences = sent_tokenize(text)
    avg_sentence_length = len(words) / len(sentences) if sentences else 0

    complex_words = [w for w in words if is_complex(w)]
    complex_word_count = len(complex_words)

    percentage_complex = complex_word_count / len(words) if words else 0
    fog_index = 0.4 * (avg_sentence_length + percentage_complex)

    return avg_sentence_length, complex_word_count, percentage_complex, fog_index