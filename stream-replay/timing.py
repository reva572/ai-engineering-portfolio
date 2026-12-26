"""Compare visible response timing from recorded streaming events."""
import argparse
import json
from pathlib import Path


def measure(events):
    first = last = None
    previous = 0
    for event in events:
        elapsed = event["ms"]
        if type(elapsed) is not int or elapsed < previous:
            raise ValueError("Expected nonnegative, nondecreasing integer millisecond offsets")
        previous = elapsed
        if not isinstance(event["text"], str):
            raise ValueError("Each text delta must be a string")
        if event["text"].strip():
            if first is None:
                first = elapsed
            last = elapsed
    if first is None:
        raise ValueError("Stream contains no visible text")
    return first, last


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        traces = json.loads(args.trace.read_text(encoding="utf-8"))
        if not isinstance(traces, dict) or not traces:
            raise ValueError("Supply a nonempty mapping of names to event arrays")
        for name, events in traces.items():
            first, last = measure(events)
            print(f"{name}: first visible text {first} ms | last visible text {last} ms")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
