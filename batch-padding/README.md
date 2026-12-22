# Inference batch padding

A model that accepts rectangular input batches pads shorter sequences to the longest sequence in each batch. This offline estimator compares the supplied input order with ascending token length, keeping the batch size fixed.

Run from this directory with Python 3.8 or later:

```sh
python3 batching.py lengths.json
python3 batching.py lengths.json --batch-size 3
python3 -m unittest -v
```

In the six-input example, the first pair has lengths 8 and 100 and needs 92 padding tokens. Across all pairs, input order uses 264 padding tokens. Sorting uses 88, reducing total token slots from 588 to 412. Try a batch size of three to see how well the group boundaries fit this dataset.

Supply a JSON array of positive integer lengths measured with the model's tokenizer. This estimate assumes padding to the batch maximum and counts actual items in a partial final batch. It measures input slots, not elapsed inference time. Sorting also requires a pool of available requests, which may add waiting time in a live service.
