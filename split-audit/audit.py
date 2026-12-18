"""Find evaluation examples that also appear in training data."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import unicodedata


def examples(path):
    with path.open(encoding="utf-8") as source:
        for line_number, line in enumerate(source, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"{path}:{line_number}: invalid JSON") from error
            if not isinstance(row, dict) or not isinstance(row.get("text"), str):
                raise ValueError(f"{path}:{line_number}: expected a text field containing a string")
            key = " ".join(unicodedata.normalize("NFKC", row["text"]).casefold().split())
            if not key:
                raise ValueError(f"{path}:{line_number}: empty text")
            yield line_number, key


def audit(train, evaluation):
    training_lines = defaultdict(list)
    for line, key in examples(train):
        training_lines[key].append(line)
    matches = []
    total = 0
    for line, key in examples(evaluation):
        total += 1
        if key in training_lines:
            matches.append({"evaluation_line": line, "training_lines": training_lines[key]})
    return {"evaluation_rows": total, "overlapping_rows": len(matches), "matches": matches}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("train", type=Path)
    parser.add_argument("evaluation", type=Path)
    args = parser.parse_args()
    try:
        report = audit(args.train, args.evaluation)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(report, indent=2))
    return int(bool(report["matches"]))


if __name__ == "__main__":
    raise SystemExit(main())
