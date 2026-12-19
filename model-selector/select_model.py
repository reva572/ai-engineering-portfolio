"""Choose the lowest-cost eligible model from benchmark summaries."""
import argparse
import csv
import math
from decimal import Decimal, InvalidOperation


def choose(rows, min_accuracy, max_latency):
    eligible = []
    for row in rows:
        accuracy = float(row["accuracy_pct"])
        latency = float(row["p95_ms"])
        cost = Decimal(row["usd_per_1000_requests"])
        if not (0 <= accuracy <= 100 and math.isfinite(latency) and latency >= 0
                and cost.is_finite() and cost >= 0 and row["model"].strip()):
            raise ValueError("Invalid benchmark measurement or model name")
        if accuracy >= min_accuracy and latency <= max_latency:
            eligible.append((cost, -accuracy, latency, row["model"]))
    return min(eligible) if eligible else None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("--min-accuracy", type=float, default=90)
    parser.add_argument("--max-ms", type=float, default=500)
    args = parser.parse_args()
    if not (0 <= args.min_accuracy <= 100 and math.isfinite(args.max_ms) and args.max_ms >= 0):
        parser.error("Use accuracy from 0 to 100 and a nonnegative finite latency")
    try:
        with open(args.csv_file, newline="", encoding="utf-8") as source:
            best = choose(csv.DictReader(source), args.min_accuracy, args.max_ms)
    except (ValueError, TypeError, KeyError, InvalidOperation, OSError) as error:
        parser.exit(2, f"Invalid benchmark input: {error}\n")
    if best is None:
        print("No model meets both requirements.")
    else:
        cost, negative_accuracy, latency, name = best
        print(f"{name}: {-negative_accuracy:g}% accuracy, {latency:g} ms p95, USD {cost} per 1,000 requests")
