"""Replay request keys against a least-recently-used inference cache."""
import argparse
import json
from collections import OrderedDict
from pathlib import Path


def replay(keys, capacity):
    if capacity < 0:
        raise ValueError("Capacity must be nonnegative")
    cache = OrderedDict()
    hits = misses = 0
    for key in keys:
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Each request key must be a nonempty string")
        if key in cache:
            hits += 1
            cache.move_to_end(key)
        else:
            misses += 1
            if capacity:
                cache[key] = None
                if len(cache) > capacity:
                    cache.popitem(last=False)
    return hits, misses


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--capacity", type=int, default=2)
    args = parser.parse_args()
    try:
        keys = json.loads(args.trace.read_text(encoding="utf-8"))
        if not isinstance(keys, list):
            raise ValueError("Expected a JSON array of request keys")
        hits, calls = replay(keys, args.capacity)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"Requests: {len(keys)} | Cache hits: {hits} | Model calls: {calls}")
