"""Train a small multinomial Naive Bayes classifier on synthetic messages."""
import argparse
import math
import re
from collections import Counter

TRAIN = {
    "Spam": ["claim your free prize", "win a cash prize", "free reward claim now",
             "collect your bonus cash", "winner claim your reward", "win a free voucher"],
    "Personal": ["meet for lunch", "see you at lunch", "bring your notes to class",
                 "the meeting starts at noon", "see you after class", "meet me at the station"],
}


def predict(message):
    counts = {label: Counter(re.findall(r"[a-z]+", " ".join(rows).lower()))
              for label, rows in TRAIN.items()}
    vocab = set.union(*(set(words) for words in counts.values()))
    known = [w for w in re.findall(r"[a-z]+", message.lower()) if w in vocab]
    if not known:
        return "Unknown", []
    # Equal class priors because the training set is balanced.
    weights = {}
    for word in known:
        probabilities = [(counts[label][word] + 1) / (counts[label].total() + len(vocab))
                         for label in ("Spam", "Personal")]
        weights[word] = math.log(probabilities[0] / probabilities[1])
    score = sum(weights[word] for word in known)
    label = "Spam" if score > 0 else "Personal" if score < 0 else "Unknown"
    return label, sorted(weights, key=lambda w: abs(weights[w]), reverse=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message")
    label, words = predict(parser.parse_args().message)
    print(label)
    print("Recognized words by strength of evidence:", ", ".join(words) or "none")
