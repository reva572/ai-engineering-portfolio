"""Compare binary event probabilities with observed outcomes."""
import argparse
import csv
import math


def summarize(rows):
    groups = [[], [], [], []]
    errors = []
    for row in rows:
        probability = float(row["probability"])
        outcome = int(row["outcome"])
        if not 0 <= probability <= 1 or outcome not in (0, 1):
            raise ValueError("Expected a probability in [0,1] and outcome 0 or 1")
        groups[min(int(probability * 4), 3)].append((probability, outcome))
        errors.append((probability - outcome) ** 2)
    if not errors:
        raise ValueError("No predictions supplied")
    return math.fsum(errors) / len(errors), groups


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, newline="", encoding="utf-8") as source:
            score, groups = summarize(csv.DictReader(source))
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as error:
        parser.exit(2, f"Invalid input: {error}\n")
    print(f"Brier score: {score:.4f}")
    for group in groups:
        if group:
            predicted, observed = zip(*group)
            print(f"{len(group)} cases: predicted {sum(predicted)/len(group):.0%}, "
                  f"observed {sum(observed)/len(group):.0%}")
