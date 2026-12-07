"""Classify synthetic support tickets with multinomial naive Bayes."""
from collections import Counter
from math import log
import re
import sys

TRAINING = {
    "billing": ["invoice payment failed", "refund for charge", "payment or billing invoice"],
    "access": ["cannot login password", "account access reset", "reset password login"],
    "delivery": ["order tracking shipment", "missing package delivery", "shipment delayed order"],
}

def words(text):
    return re.findall(r"[a-z]+", text.lower())

def predict(text):
    counts = {label: Counter(words(" ".join(samples))) for label, samples in TRAINING.items()}
    vocabulary = set().union(*counts.values())
    tokens = [word for word in words(text) if word in vocabulary]
    if not tokens:
        return "unknown"
    def score(label):
        counts_by_word = counts[label]
        denominator = counts_by_word.total() + len(vocabulary)
        return sum(log((counts_by_word[token] + 1) / denominator) for token in tokens)
    return max(counts, key=score)

if __name__ == "__main__":
    print(predict(" ".join(sys.argv[1:])))
