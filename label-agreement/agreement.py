"""Measure agreement between two reviewers of the same examples."""
import argparse
import csv
from collections import Counter


def summarize(rows):
    left, right = Counter(), Counter()
    ids, conflicts = set(), []
    for row in rows:
        item, a, b = [(row.get(key) or "").strip() for key in ("id", "a", "b")]
        if not all((item, a, b)) or item in ids:
            raise ValueError("Each row needs a unique ID and two nonempty labels")
        ids.add(item)
        left[a] += 1
        right[b] += 1
        if a != b:
            conflicts.append((item, a, b))
    n = len(ids)
    if not n:
        raise ValueError("Supply at least one labeled example")
    matches = n - len(conflicts)
    expected_pairs = sum(count * right[label] for label, count in left.items())
    denominator = n * n - expected_pairs
    kappa = (matches * n - expected_pairs) / denominator if denominator else None
    return matches, n, kappa, conflicts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8", newline="") as source:
            matches, n, kappa, conflicts = summarize(csv.DictReader(source))
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
    print(f"Agreement: {matches}/{n} ({matches/n:.1%})")
    print("Cohen's kappa:", "undefined" if kappa is None else f"{kappa:.3f}")
    for item, a, b in conflicts:
        print(f"{item}: {a} vs {b}")
