# Probability calibration check

When a classifier predicts a 90% chance that a ticket will escalate, how often does escalation actually happen? This Python CLI compares saved probabilities with binary outcomes.

From this folder run:

```sh
python3 calibration.py demo.csv
python3 -m unittest -v
```

Each CSV row contains the predicted probability of escalation and its observed outcome (1 for escalation, 0 otherwise). The tool groups probabilities into four equal-width intervals and prints the average forecast and the actual event rate for each occupied interval. The Brier score averages the squared distance between probability and outcome. Zero is perfect.

In the eight synthetic tickets, three of four predictions scored at 90% escalated (75%), while one of four scored at 10% escalated (25%). The Brier score is 0.2100. Four examples per group are too few to infer a stable calibration gap. Larger held-out samples give more informative estimates.
