# Evaluating retrieval before generation

A support assistant retrieves help articles before drafting an answer. This Python CLI compares ranked article IDs against labeled queries, so a developer can evaluate retrieval independently of the language model.

Run from this directory with Python 3.8 or later.

```sh
python3 evaluate.py baseline.json -k 2
python3 evaluate.py candidate.json -k 2
python3 -m unittest
```

Both example rankings find a relevant article for both queries. Moving the password reset article from second to first increases mean reciprocal rank from 0.75 to 1.00 while hit rate stays at 1.00. Reciprocal rank rewards finding the first relevant document early. It ignores additional relevant documents further down the list.

The two synthetic queries illustrate metric behavior. To compare real retrievers, run them against the same held-out queries, label relevant article IDs independently, and export each ranked list in the example JSON format.
