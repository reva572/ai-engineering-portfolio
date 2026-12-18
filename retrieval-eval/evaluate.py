"""Compare ranked search results against human relevance labels."""
import argparse
import json
from pathlib import Path
from statistics import mean


def evaluate(cases, k):
    if k < 1 or not cases:
        raise ValueError("Provide at least one query and a positive cutoff")
    reciprocal_ranks = []
    for case in cases:
        relevant = set(case["relevant"])
        if not relevant:
            raise ValueError("Every query needs a relevance label")
        rank = next((i for i, doc in enumerate(case["ranked"][:k], 1)
                     if doc in relevant), None)
        reciprocal_ranks.append(1 / rank if rank else 0)
    return {"queries": len(cases), "hit_rate": mean(r > 0 for r in reciprocal_ranks),
            "mean_reciprocal_rank": mean(reciprocal_ranks)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("-k", type=int, default=3)
    args = parser.parse_args()
    print(json.dumps(evaluate(json.loads(args.results.read_text()), args.k), indent=2))
