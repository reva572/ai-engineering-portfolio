"""Measure padding required by two offline inference batch orders."""
import argparse
import json
from pathlib import Path


def padding(lengths, batch_size):
    if batch_size < 1 or not lengths:
        raise ValueError("Supply a positive batch size and at least one length")
    if any(type(length) is not int or length < 1 for length in lengths):
        raise ValueError("Each token length must be a positive integer")
    total = 0
    for start in range(0, len(lengths), batch_size):
        batch = lengths[start:start + batch_size]
        total += max(batch) * len(batch) - sum(batch)
    return total


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lengths", type=Path, help="JSON array of input token counts")
    parser.add_argument("--batch-size", type=int, default=2)
    args = parser.parse_args()
    try:
        lengths = json.loads(args.lengths.read_text(encoding="utf-8"))
        if not isinstance(lengths, list):
            raise ValueError("Expected a JSON array")
        original = padding(lengths, args.batch_size)
        grouped = padding(sorted(lengths), args.batch_size)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Invalid input: {error}\n")
    print(f"Input order: {original} padding tokens")
    print(f"Length order: {grouped} padding tokens")
    print(f"Token slots used: {sum(lengths) + original} vs {sum(lengths) + grouped}")
