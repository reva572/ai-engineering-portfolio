"""Compare two sets of short answers against labeled cases in a CSV."""
import argparse
import csv


def normalize(answer):
    return " ".join(answer.casefold().split())


def compare(rows):
    results = []
    seen = set()
    for row in rows:
        if any(not (row.get(key) or "").strip() for key in ("question", "expected")):
            raise ValueError("Each row needs a question and an expected answer")
        question = row["question"].strip()
        if question in seen:
            raise ValueError(f"Repeated question: {question}")
        seen.add(question)
        expected = normalize(row["expected"])
        before = normalize(row["baseline"] or "") == expected
        after = normalize(row["candidate"] or "") == expected
        results.append((question, before, after))
    if not results:
        raise ValueError("No cases to compare")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source)
            if not {"question", "expected", "baseline", "candidate"} <= set(reader.fieldnames or []):
                raise ValueError("Required columns: question, expected, baseline, candidate")
            cases = compare(reader)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"{error}\n")
    print(f"Baseline: {sum(old for _, old, _ in cases)}/{len(cases)} correct")
    print(f"Candidate: {sum(new for _, _, new in cases)}/{len(cases)} correct")
    for question, old, new in cases:
        if old != new:
            print(f"{'Fixed' if new else 'Regressed'}: {question}")
