# Support topic drift monitor

A support assistant evaluated mostly on account and shipping questions may later receive more billing questions. Compare two CSV exports with one labeled ticket per row and a topic column. The CLI uses the Python standard library.

From this directory run:

```sh
python3 monitor.py baseline.csv current.csv
python3 -m unittest -v
```

Both synthetic windows contain eight tickets. Billing grows from 2 to 5 tickets, increasing its share from 25% to 62.5%. Account and shipping shrink by 25 and 12.5 percentage points respectively.

The overall shift is total variation distance: half the sum of absolute differences in topic proportions. It is zero for identical mixes and one for windows with no shared topics. Normalizing by ticket count allows windows of different sizes. Use consistent topic labels in both exports. With small samples, random variation can produce a large shift. To check whether answer quality also changed, evaluate labeled answers for the affected topics.
