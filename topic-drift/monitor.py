"""Compare topic proportions across two windows of support tickets."""
import argparse
import csv
from collections import Counter


def load(path):
    with open(path, encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        if "topic" not in (reader.fieldnames or []):
            raise ValueError("Expected a topic column")
        counts = Counter()
        for row in reader:
            topic = (row["topic"] or "").strip().casefold()
            if not topic:
                raise ValueError(f"Missing topic on line {reader.line_num}")
            counts[topic] += 1
        if not counts:
            raise ValueError("Each window needs at least one ticket")
        return counts


def compare(before, after):
    old_total, new_total = sum(before.values()), sum(after.values())
    changes = {topic: after[topic] / new_total - before[topic] / old_total
               for topic in before.keys() | after.keys()}
    distance = sum(abs(change) for change in changes.values()) / 2
    return changes, distance


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline")
    parser.add_argument("current")
    args = parser.parse_args()
    try:
        changes, distance = compare(load(args.baseline), load(args.current))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Input error: {error}\n")
    print(f"Topic mix shift: {distance:.1%}")
    for topic in sorted(changes, key=lambda t: (-abs(changes[t]), t)):
        print(f"{topic}: {100 * changes[topic]:+.1f} percentage points")
