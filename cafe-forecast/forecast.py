"""Compare two one-day forecasts using only orders known at prediction time."""
import argparse
import csv
from datetime import date, timedelta
from statistics import mean


def load_orders(path):
    dates, orders = [], []
    with open(path, newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            day = date.fromisoformat(row["date"])
            count = int(row["orders"])
            if count < 0 or (dates and day != dates[-1] + timedelta(days=1)):
                raise ValueError("Expected nonnegative orders on consecutive dates")
            dates.append(day)
            orders.append(count)
    if len(orders) < 8:
        raise ValueError("Provide at least eight daily observations")
    return dates[-1], orders


def benchmark(orders):
    errors = {}
    for name, lag in [("Yesterday", 1), ("Same weekday last week", 7)]:
        errors[name] = mean(abs(orders[i] - orders[i-lag]) for i in range(7, len(orders)))
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        last_date, orders = load_orders(args.csv_file)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Invalid order history: {error}\n")
    for name, error in benchmark(orders).items():
        print(f"{name}: off by {error:.1f} orders on average")
    print(f"Forecasts for {last_date + timedelta(days=1)}:")
    print(f"  Yesterday method: {orders[-1]} orders")
    print(f"  Same weekday last week: {orders[-7]} orders")
