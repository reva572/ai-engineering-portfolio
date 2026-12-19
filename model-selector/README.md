# Model selector

Suppose a support team needs at least 90% correct answers and a 95th-percentile response time of at most 500 milliseconds. Which eligible model has the lowest cost per thousand requests?

Run from this folder with Python 3.8+.

```sh
python3 select_model.py benchmarks.csv
python3 select_model.py benchmarks.csv --min-accuracy 95
python3 select_model.py benchmarks.csv --min-accuracy 95 --max-ms 800
python3 -m unittest -v
```

Steady wins the first comparison at USD 0.85 per thousand requests. The second returns no match. Relaxing the latency limit in the third admits Deep. The p95 figure is the time within which roughly 95% of requests finish.

The CSV contains illustrative measurements for fictional models. To use your own, benchmark each candidate on the same labeled questions, request mix and hardware or serving configuration. Supply aggregate accuracy, p95 latency and cost per thousand requests in the same columns. Equal costs are resolved by higher accuracy, then lower latency, then name. Small evaluation sets can make an accuracy threshold sensitive to a single answer.
