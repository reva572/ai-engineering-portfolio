"""Compare a reference transcript with a speech recognizer's output."""
import argparse


def align(reference, transcript):
    expected = reference.casefold().split()
    actual = transcript.casefold().split()
    if not expected:
        raise ValueError("Supply a reference containing at least one word")
    costs = [list(range(len(actual) + 1))]
    for i, word in enumerate(expected, 1):
        row = [i]
        for j, heard in enumerate(actual, 1):
            row.append(min(costs[-1][j-1] + (word != heard),
                           costs[-1][j] + 1, row[-1] + 1))
        costs.append(row)
    edits = []
    i, j = len(expected), len(actual)
    while i or j:
        if i and j and costs[i][j] == costs[i-1][j-1] + (expected[i-1] != actual[j-1]):
            if expected[i-1] != actual[j-1]:
                edits.append(("replace", expected[i-1], actual[j-1]))
            i -= 1
            j -= 1
        elif i and costs[i][j] == costs[i-1][j] + 1:
            edits.append(("delete", expected[i-1], ""))
            i -= 1
        else:
            edits.append(("insert", "", actual[j-1]))
            j -= 1
    return list(reversed(edits)), len(expected)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference")
    parser.add_argument("transcript")
    args = parser.parse_args()
    try:
        edits, words = align(args.reference, args.transcript)
    except ValueError as error:
        parser.error(str(error))
    print(f"Word error rate: {len(edits)}/{words} ({len(edits)/words:.1%})")
    for operation, before, after in edits:
        print(f"{operation}: {before or '∅'} -> {after or '∅'}")
