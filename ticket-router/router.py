"""Route support tickets using example tickets as labeled neighbors."""
import argparse
import re
from math import sqrt

EXAMPLES = {
    "Billing": ["charged twice for my order", "refund a duplicate payment", "download an invoice"],
    "Accounts": ["reset a forgotten password", "locked out of account", "update login email"],
    "Shipping": ["track a missing parcel", "change delivery address", "package arrived damaged"],
}
STOP_WORDS = set("a an the i my of for to can how do me please was it".split())


def tokens(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP_WORDS


def route(text):
    query = tokens(text)
    scores = []
    for team, examples in EXAMPLES.items():
        candidates = []
        for example in examples:
            words = tokens(example)
            overlap = query & words
            score = len(overlap) / sqrt(max(1, len(query)) * len(words))
            candidates.append((score, example))
        score, example = max(candidates)
        scores.append((score, team, example))
    scores.sort(reverse=True)
    best, team, example = scores[0]
    if best < 0.45:
        return "Human review", "Too little in common with the labeled examples."
    if best - scores[1][0] < 0.15:
        return "Human review", "Two teams have similarly close examples."
    return team, f'Closest example: "{example}"'


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ticket", help="A support message in quotes")
    team, reason = route(parser.parse_args().ticket)
    print(f"{team} — {reason}")
