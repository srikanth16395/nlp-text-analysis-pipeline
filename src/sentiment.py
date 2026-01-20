def calculate_sentiment(words, positive_words, negative_words):
    positive_score = sum(1 for w in words if w in positive_words)
    negative_score = sum(1 for w in words if w in negative_words)

    polarity_score = (positive_score - negative_score) / (
        (positive_score + negative_score) + 1e-6
    )

    subjectivity_score = (positive_score + negative_score) / (len(words) + 1e-6)

    return positive_score, negative_score, polarity_score, subjectivity_score