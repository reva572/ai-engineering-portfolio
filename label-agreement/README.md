# Label agreement audit

Two reviewers independently decide which support tickets are urgent. Before training on their decisions, inspect disagreements and measure how much their agreement exceeds what their label frequencies alone would predict.

From this folder, run with Python 3.8 or later:

```sh
python3 agreement.py demo.csv
python3 -m unittest -v
```

In the ten synthetic tickets, both reviewers mark eight as standard and two as urgent. They agree on eight tickets, while independent draws at their respective label frequencies would agree 68% of the time. Cohen’s kappa is (0.80 − 0.68) / (1 − 0.68) = 0.375. T08 and T09 are the examples to discuss when refining the urgency rubric.

For your own evaluation, supply one row per item with a unique id and two categorical labels in columns a and b. Labels are case-sensitive. A constant shared label makes kappa undefined. Agreement measures reviewer consistency; both people could still make the same mistake.
