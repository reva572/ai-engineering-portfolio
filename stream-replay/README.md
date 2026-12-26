# Streaming response timing

Which assistant feels faster when both stream the same answer? Replay client-side traces and compare the arrival of the first and last chunks containing visible text.

From this folder run with Python 3.8 or later:

```sh
python3 timing.py example.json
python3 -m unittest -v
```

In the synthetic example, Early start shows “Order” at 80 ms and finishes “Order received.” at 730 ms. Fast finish begins 150 ms later but delivers the complete text 320 ms sooner.

For your own comparison, supply a JSON object mapping each stream name to an ordered array of text deltas. Record integer milliseconds since sending the request using the same client clock. Empty and whitespace-only chunks do not count toward either metric. These timings describe text arrival. UI rendering and reader comprehension require separate measurements.
