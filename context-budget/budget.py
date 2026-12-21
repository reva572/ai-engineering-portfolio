"""Measure evidence coverage when assembling a retrieval context."""
import argparse
import json
from pathlib import Path


def assess(case, budget):
    evidence = set(case["required"])
    if not evidence or budget < 1:
        raise ValueError("Supply evidence IDs and a positive token budget")
    used = 0
    selected = []
    seen = set()
    for chunk, size in case["ranked_chunks"]:
        if chunk in seen or type(size) is not int or size <= 0:
            raise ValueError("Expected distinct chunk IDs and positive integer token counts")
        seen.add(chunk)
        if used + size <= budget:
            selected.append(chunk)
            used += size
    return used, selected, evidence.difference(selected)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    parser.add_argument("--tokens", type=int, default=100)
    args = parser.parse_args()
    try:
        used, selected, missing = assess(json.loads(args.case.read_text()), args.tokens)
    except (ValueError, KeyError, OSError, TypeError) as error:
        parser.exit(2, f"Input error: {error}\n")
    print(f"Context: {used}/{args.tokens} tokens; selected: {', '.join(selected) or 'none'}")
    print(f"Missing evidence: {', '.join(sorted(missing)) or 'none'}")
