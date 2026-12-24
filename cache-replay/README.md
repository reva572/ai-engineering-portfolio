# Inference cache replay

How many model calls would a small response cache save on a recorded workload? Replay an ordered list of request keys through an initially empty cache. Hits refresh recency. When the cache fills, inserting a new key evicts the least recently used entry.

From this folder run with Python 3.8 or later:

```sh
python3 replay.py trace.json --capacity 2
python3 replay.py trace.json --capacity 3
python3 -m unittest -v
```

In six synthetic requests, two slots yield two hits and four model calls. Three slots yield three hits and three calls because the opening-hours response survives until its next use. Use capacity zero to measure the uncached baseline.

Supply a JSON array of opaque keys in arrival order. Each key should identify requests whose responses can safely be reused, including the relevant user scope, model version, settings and input. The simulator assumes sequential requests, equal-sized entries and no expiry. It estimates call counts; cost and latency depend on the actual requests.
